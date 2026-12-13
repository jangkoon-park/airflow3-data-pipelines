import asyncio
from typing import Any

from airflow.models import BaseOperator
from airflow.triggers.base import BaseTrigger, TriggerEvent
from airflow.utils.context import Context


from .hooks import MovielensHook
import uuid

class MovielensSensorAsync(BaseOperator):
    """
    Deferable sensor that waits until an XCom becomes available.
    """

    template_fields = ("_start_date", "_end_date")

    def __init__(self,
                 conn_id:str, 
                 start_date:str="{{data_interval_start | ds}}", 
                 end_date:str="{{data_interval_end | ds}}",
                 sleep_interval: int = 30, 
                 **kwargs
            ):
        super().__init__(**kwargs)
        self._sleep_interval = sleep_interval
        self._conn_id = conn_id
        self._start_date = start_date
        self._end_date = end_date
        self._timeout = kwargs.get('execution_timeout')

    def execute(self, context: Context) -> None:

        self.defer(
            trigger=MovielensTrigger(
                conn_id=self._conn_id,
                sleep_interval=self._sleep_interval,
                start_date=self._start_date,
                end_date=self._end_date,
            ),
            method_name='execute_complete',
            timeout = self._timeout
        )

    def execute_complete(self,context: Context, event: dict[str, Any] | None = None ) -> None:
        self.log.info(
                f"Movie Ratings are Available! for {self._start_date}-{self._end_date}"
            )



class MovielensTrigger(BaseTrigger):
    def __init__(self,          
                 conn_id, 
                 start_date, 
                 end_date,
                 sleep_interval, 

            ):
        super().__init__()
        self._sleep_interval = sleep_interval
        self._conn_id = conn_id
        self._start_date = start_date
        self._end_date = end_date


    def serialize(self):
        return ("airflow_movielens.triggers.MovielensTrigger", {
                "sleep_interval": self._sleep_interval,
                "conn_id": self._conn_id,
                "start_date": self._start_date,
                "end_date": self._end_date,
            }
        )
  
    async def run(self):
        with MovielensHook(self._conn_id) as hook:
            hook.get_conn()
            while True:
                record = await asyncio.to_thread(
                    lambda: next(
                        hook.get_ratings(
                            start_date=self._start_date,
                            end_date=self._end_date,
                            batch_size=1,
                        ),
                        None,
                    )
                )

                if record is not None:
                    self.log.info(
                        f"Found ratings for {self._start_date} to {self._end_date}, continuing!"
                    )
                    break

                self.log.info(
                    f"Didn't find any ratings for {self._start_date} to {self._end_date}, waiting..."
                )
                await asyncio.sleep(self._sleep_interval)

        yield TriggerEvent(str(uuid.uuid4()))

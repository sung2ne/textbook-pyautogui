import schedule
import time
import logging
import functools
from typing import Callable, Any


def catch_exceptions(job_func: Callable) -> Callable:
    """스케줄된 작업의 예외를 잡아 로그만 남기고 스케줄러를 유지합니다."""
    @functools.wraps(job_func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        try:
            return job_func(*args, **kwargs)
        except Exception as exc:
            logging.error("[%s] 작업 실패: %s", job_func.__name__, exc, exc_info=True)
    return wrapper


@catch_exceptions
def risky_job() -> None:
    raise RuntimeError("의도적 오류 — 스케줄러는 계속 돌아갑니다.")


schedule.every(10).seconds.do(risky_job)

while True:
    schedule.run_pending()
    time.sleep(1)

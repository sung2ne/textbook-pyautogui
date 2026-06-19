import csv
import time
import logging
import statistics
from pathlib import Path
from datetime import datetime
from contextlib import contextmanager
from dataclasses import dataclass, field, asdict

logger = logging.getLogger(__name__)
METRICS_FILE = "logs/metrics.csv"


@dataclass
class StepMetric:
    timestamp:   str
    task_name:   str
    step_name:   str
    status:      str      # "success" | "failure" | "skipped"
    duration_ms: float
    error_msg:   str = ""


class MetricsCollector:
    """실행 시간과 성공/실패를 수집하고 CSV에 저장합니다."""

    def __init__(self, task_name: str, metrics_file: str = METRICS_FILE):
        self._task      = task_name
        self._file      = metrics_file
        self._records: list[StepMetric] = []
        Path(metrics_file).parent.mkdir(parents=True, exist_ok=True)

    @contextmanager
    def measure(self, step_name: str):
        """단계 실행 시간과 결과를 측정하는 컨텍스트 매니저입니다."""
        start    = time.perf_counter()
        status   = "success"
        err_msg  = ""

        try:
            yield
        except Exception as e:
            status  = "failure"
            err_msg = str(e)[:200]
            raise
        finally:
            elapsed_ms = round((time.perf_counter() - start) * 1000, 1)
            record = StepMetric(
                timestamp   = datetime.now().isoformat(timespec="seconds"),
                task_name   = self._task,
                step_name   = step_name,
                status      = status,
                duration_ms = elapsed_ms,
                error_msg   = err_msg,
            )
            self._records.append(record)
            icon = "O" if status == "success" else "X"
            logger.debug(f"  {icon} {step_name}: {elapsed_ms}ms")

    def save(self) -> None:
        """수집된 메트릭을 CSV 파일에 추가합니다."""
        file_exists = Path(self._file).exists()
        with open(self._file, "a", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=StepMetric.__dataclass_fields__.keys())
            if not file_exists:
                writer.writeheader()
            for record in self._records:
                writer.writerow(asdict(record))
        logger.debug(f"메트릭 저장: {len(self._records)}건 → {self._file}")

    def summary(self) -> dict:
        """이번 실행의 요약 통계를 반환합니다."""
        total   = len(self._records)
        success = sum(1 for r in self._records if r.status == "success")
        failure = total - success
        durations = [r.duration_ms for r in self._records]

        return {
            "total":       total,
            "success":     success,
            "failure":     failure,
            "success_rate": round(success / total * 100, 1) if total else 0,
            "total_ms":    round(sum(durations), 1),
            "avg_ms":      round(statistics.mean(durations), 1) if durations else 0,
            "max_ms":      round(max(durations), 1) if durations else 0,
        }


def analyze_metrics(
    metrics_file: str = METRICS_FILE,
    task_name: str | None = None,
    last_n: int = 100,
) -> None:
    """저장된 메트릭을 분석해 통계를 출력합니다."""
    if not Path(metrics_file).exists():
        print("메트릭 파일이 없습니다.")
        return

    records: list[dict] = []
    with open(metrics_file, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if task_name is None or row["task_name"] == task_name:
                records.append(row)

    records = records[-last_n:]   # 최근 N건만 분석

    if not records:
        print("분석할 데이터가 없습니다.")
        return

    total   = len(records)
    success = sum(1 for r in records if r["status"] == "success")
    failure = total - success
    durations = [float(r["duration_ms"]) for r in records]

    print(f"\n{'='*50}")
    print(f" 메트릭 분석 (최근 {total}건)")
    if task_name:
        print(f" 작업: {task_name}")
    print(f"{'='*50}")
    print(f" 성공률:     {success}/{total} ({success/total*100:.1f}%)")
    print(f" 평균 시간:  {statistics.mean(durations):.1f}ms")
    print(f" 최대 시간:  {max(durations):.1f}ms")
    print(f" 중앙값:     {statistics.median(durations):.1f}ms")

    # 단계별 성공률
    from collections import defaultdict
    step_stats: dict = defaultdict(lambda: {"ok": 0, "fail": 0})
    for r in records:
        key = r["step_name"]
        if r["status"] == "success":
            step_stats[key]["ok"] += 1
        else:
            step_stats[key]["fail"] += 1

    print(f"\n 단계별 성공률:")
    for step, stats in step_stats.items():
        total_step = stats["ok"] + stats["fail"]
        rate = stats["ok"] / total_step * 100
        bar  = "#" * int(rate / 5)
        print(f"  {step:<30} {rate:5.1f}% {bar}")
    print(f"{'='*50}\n")


# ── 사용 예시 ─────────────────────────────────────────────────────────
if __name__ == "__main__":
    import sys

    if "--analyze" in sys.argv:
        analyze_metrics(last_n=200)
        raise SystemExit(0)

    # 메트릭 수집 예시
    collector = MetricsCollector("excel_input")

    with collector.measure("CSV 로드"):
        time.sleep(0.05)   # 실제 작업 대체

    with collector.measure("시작 셀 탐색"):
        time.sleep(0.12)

    try:
        with collector.measure("100행 입력"):
            time.sleep(0.80)
            # 10% 확률로 실패 시뮬레이션
            import random
            if random.random() < 0.1:
                raise RuntimeError("입력 필드 미발견")
    except RuntimeError:
        pass

    collector.save()
    summary = collector.summary()
    print(f"이번 실행: {summary}")

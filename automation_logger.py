import logging
import sys
from pathlib import Path
from datetime import datetime


def setup_logger(
    name: str,
    log_dir: str = "logs",
    level: int = logging.DEBUG,
) -> logging.Logger:
    """자동화 스크립트 전용 로거를 생성합니다.

    FileHandler: DEBUG 이상 (logs/ 폴더)
    StreamHandler: INFO 이상 (터미널)
    """
    Path(log_dir).mkdir(parents=True, exist_ok=True)

    logger    = logging.getLogger(name)
    logger.setLevel(level)

    # 중복 핸들러 방지
    if logger.handlers:
        return logger

    # 로그 파일명: automation_20260525.log
    today     = datetime.now().strftime("%Y%m%d")
    log_file  = Path(log_dir) / f"{name}_{today}.log"

    # 파일 핸들러 (DEBUG 이상, UTF-8)
    fh = logging.FileHandler(log_file, encoding="utf-8")
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(_get_formatter(detailed=True))

    # 스트림 핸들러 (INFO 이상, 컬러)
    sh = logging.StreamHandler(sys.stdout)
    sh.setLevel(logging.INFO)
    sh.setFormatter(_get_formatter(detailed=False))

    logger.addHandler(fh)
    logger.addHandler(sh)
    return logger


def _get_formatter(detailed: bool) -> logging.Formatter:
    if detailed:
        fmt = "%(asctime)s [%(levelname)-8s] %(name)s:%(lineno)d — %(message)s"
    else:
        fmt = "%(asctime)s [%(levelname)s] %(message)s"
    return logging.Formatter(fmt, datefmt="%Y-%m-%d %H:%M:%S")


class StepLogger:
    """단계별 진행 상황을 구조화해서 기록하는 래퍼입니다."""

    def __init__(self, logger: logging.Logger, total: int):
        self._logger = logger
        self._total  = total
        self._step   = 0
        self._errors = 0

    def start(self, description: str) -> None:
        self._step += 1
        self._logger.info(f"[{self._step:02d}/{self._total:02d}] 시작: {description}")

    def success(self, detail: str = "") -> None:
        msg = f"[{self._step:02d}/{self._total:02d}] 완료"
        if detail:
            msg += f": {detail}"
        self._logger.info(msg)

    def warn(self, detail: str) -> None:
        self._logger.warning(f"[{self._step:02d}/{self._total:02d}] 경고: {detail}")

    def fail(self, detail: str) -> None:
        self._errors += 1
        self._logger.error(f"[{self._step:02d}/{self._total:02d}] 실패: {detail}")

    def summary(self) -> None:
        success_count = self._total - self._errors
        self._logger.info(
            f"=== 완료: {success_count}/{self._total} 성공, {self._errors} 실패 ==="
        )


# ── 사용 예시 ─────────────────────────────────────────────────────────
if __name__ == "__main__":
    logger = setup_logger("downloader")
    step   = StepLogger(logger, total=5)

    step.start("LMS 접속")
    logger.debug("페이지 로딩 대기 중")   # 파일 로그에만 기록
    step.success("200 OK")

    step.start("다운로드 버튼 탐색")
    step.warn("첫 번째 시도 실패 — 재시도")
    step.success("3번째 시도에서 발견")

    step.start("파일 저장")
    step.fail("저장 대화상자 미응답 (5초 타임아웃)")

    step.summary()

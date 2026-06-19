import time
from pathlib import Path

def cleanup_screenshots(
    screenshot_dir: str = "logs/screenshots",
    keep_days: int = 7,
    max_files: int = 200,
) -> int:
    """스크린샷 폴더를 정리합니다.

    keep_days일 이상 된 파일을 삭제하고,
    남은 파일이 max_files를 초과하면 오래된 것부터 삭제합니다.

    Returns:
        삭제된 파일 수
    """
    dir_path   = Path(screenshot_dir)
    if not dir_path.exists():
        return 0

    cutoff     = time.time() - keep_days * 86400
    deleted    = 0

    # 날짜 기준 삭제
    for f in dir_path.glob("*.png"):
        if f.stat().st_mtime < cutoff:
            f.unlink()
            deleted += 1

    # 파일 수 제한
    remaining = sorted(dir_path.glob("*.png"), key=lambda f: f.stat().st_mtime)
    while len(remaining) > max_files:
        remaining[0].unlink()
        remaining.pop(0)
        deleted += 1

    return deleted

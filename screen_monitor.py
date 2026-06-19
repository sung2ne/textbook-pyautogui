import pyautogui
import time
from datetime import datetime
from pathlib import Path

# --- 설정 ---
SAVE_DIR     = Path("monitor_captures")   # 저장 폴더
INTERVAL_SEC = 5                          # 캡처 간격 (초)
MAX_FILES    = 10                         # 유지할 최대 파일 수
REGION       = None                       # None이면 전체 화면, (x, y, w, h)로 영역 지정 가능

def cleanup_old_files(directory: Path, max_count: int) -> None:
    """오래된 캡처 파일을 삭제해 max_count개만 유지합니다."""
    files = sorted(directory.glob("*.png"))   # 파일명 = 타임스탬프 → 오름차순 = 오래된 순
    while len(files) > max_count:
        oldest = files.pop(0)
        oldest.unlink()
        print(f"  삭제: {oldest.name}")

def capture_once(save_dir: Path, region) -> Path:
    """스크린샷 1장을 타임스탬프 파일명으로 저장하고 경로를 반환합니다."""
    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    filepath = save_dir / f"{timestamp}.png"

    if region:
        img = pyautogui.screenshot(region=region)
    else:
        img = pyautogui.screenshot()

    img.save(str(filepath))
    return filepath

def main() -> None:
    SAVE_DIR.mkdir(exist_ok=True)
    print(f"화면 모니터 시작 | 간격: {INTERVAL_SEC}초 | 최대 보관: {MAX_FILES}장")
    print("종료하려면 Ctrl+C를 누르세요.\n")

    count = 0
    try:
        while True:
            saved = capture_once(SAVE_DIR, REGION)
            count += 1
            print(f"[{count:>4}] 저장: {saved.name}")

            cleanup_old_files(SAVE_DIR, MAX_FILES)

            time.sleep(INTERVAL_SEC)

    except KeyboardInterrupt:
        print(f"\n종료. 총 {count}장 캡처했습니다.")
        remaining = list(SAVE_DIR.glob("*.png"))
        print(f"현재 보관 중: {len(remaining)}장")

if __name__ == "__main__":
    main()

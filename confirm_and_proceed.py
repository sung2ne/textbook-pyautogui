import pyautogui
import pygetwindow as gw
import time
from pathlib import Path

def confirmed(question: str, title: str = "확인") -> bool:
    """사용자에게 확인을 구하고 OK면 True, 그 외 False를 반환합니다."""
    result = pyautogui.confirm(text=question, title=title, buttons=["진행", "취소"])
    return result == "진행"


def safe_batch_process(file_paths: list[Path]) -> None:
    """
    파일 목록을 배치 처리합니다.
    시작 전, 그리고 일정 개수마다 사용자 확인을 거칩니다.
    """
    total = len(file_paths)
    if total == 0:
        pyautogui.alert("처리할 파일이 없습니다.", title="알림")
        return

    # 1단계: 전체 작업 개요 확인
    if not confirmed(f"총 {total}개 파일을 처리합니다.\n계속하시겠습니까?", title="배치 처리 시작"):
        print("사용자가 취소했습니다.")
        return

    checkpoint_every = 50   # 50개마다 중간 확인
    processed = 0
    errors = []

    for i, path in enumerate(file_paths, start=1):
        # 중간 체크포인트
        if i > 1 and (i - 1) % checkpoint_every == 0:
            remaining = total - (i - 1)
            if not confirmed(
                f"{i - 1}/{total}개 완료. 나머지 {remaining}개를 계속 처리할까요?",
                title="중간 확인"
            ):
                pyautogui.alert(f"{i - 1}개 처리 후 사용자가 중단했습니다.", title="중단")
                return

        # 실제 처리 (예시: 파일 이름 출력)
        try:
            print(f"[{i:>{len(str(total))}}/{total}] 처리 중: {path.name}")
            time.sleep(0.05)   # 실제 작업으로 교체
            processed += 1
        except Exception as e:
            errors.append((path, str(e)))
            print(f"  [오류] {path.name}: {e}")

    # 완료 보고
    summary = f"처리 완료: {processed}/{total}개"
    if errors:
        summary += f"\n오류 {len(errors)}건:\n"
        summary += "\n".join(f"  - {p.name}: {e}" for p, e in errors[:5])
        if len(errors) > 5:
            summary += f"\n  ... 외 {len(errors) - 5}건"

    pyautogui.alert(summary, title="완료")
    print(summary)


# --- 사용 예시 ---
target_dir = Path("./documents")
files = list(target_dir.glob("*.txt")) if target_dir.exists() else []
safe_batch_process(files)

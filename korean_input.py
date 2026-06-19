# 설치: pip install pyperclip
import pyautogui
import pyperclip
import time

def type_korean(text: str, x: int = None, y: int = None) -> None:
    """한글(및 모든 유니코드 문자열)을 클립보드를 통해 입력합니다."""
    if x is not None and y is not None:
        pyautogui.click(x, y)
        time.sleep(0.2)

    # 이전 클립보드 내용 백업
    original_clipboard = pyperclip.paste()

    # 입력할 텍스트를 클립보드에 복사
    pyperclip.copy(text)
    time.sleep(0.05)

    # 붙여넣기
    pyautogui.hotkey("ctrl", "v")
    time.sleep(0.1)

    # 클립보드 복원
    pyperclip.copy(original_clipboard)


# 사용 예시
type_korean("안녕하세요, 반갑습니다.", x=500, y=300)
type_korean("Python 자동화 테스트입니다.")

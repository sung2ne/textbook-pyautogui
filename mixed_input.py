import pyautogui
import pyperclip
import time

def type_text(text: str) -> None:
    """영문과 한글을 모두 지원하는 입력 함수."""
    pyperclip.copy(text)
    time.sleep(0.05)
    pyautogui.hotkey("ctrl", "v")
    time.sleep(0.1)


# 포커스를 줄 입력 필드를 먼저 클릭
pyautogui.click(500, 300)
time.sleep(0.2)

# 영문, 한글, 숫자, 특수문자 모두 가능
type_text("이름: 홍길동")
pyautogui.press("tab")
type_text("이메일: hong@example.com")
pyautogui.press("tab")
type_text("부서: 개발팀")
pyautogui.press("enter")

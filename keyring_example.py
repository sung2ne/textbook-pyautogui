import keyring
import pyautogui

SERVICE_NAME = "my_automation"
USERNAME = "office_login"

def get_or_ask_password() -> str:
    """
    저장된 비밀번호가 있으면 반환하고,
    없으면 사용자에게 물어보고 저장합니다.
    """
    stored = keyring.get_password(SERVICE_NAME, USERNAME)
    if stored:
        return stored

    # 최초 실행: 비밀번호 등록
    new_password = pyautogui.password(
        text=f"'{USERNAME}' 계정의 비밀번호를 입력하세요.\n(한 번만 입력하면 OS에 안전하게 저장됩니다)",
        title="비밀번호 등록"
    )
    if new_password is None:
        raise RuntimeError("비밀번호 입력 취소됨.")

    keyring.set_password(SERVICE_NAME, USERNAME, new_password)
    print("비밀번호가 OS 자격 증명 저장소에 저장되었습니다.")
    return new_password


def type_password_safely(field_image: str) -> None:
    """비밀번호 필드를 찾아 안전하게 입력합니다."""
    password = get_or_ask_password()
    location = pyautogui.locateCenterOnScreen(field_image, confidence=0.9)
    if location:
        pyautogui.click(location)
        pyautogui.hotkey("ctrl", "a")    # 기존 내용 전체 선택
        pyautogui.typewrite(password, interval=0.03)
    # typewrite는 터미널 로그에 문자를 남기지 않습니다.
    del password   # 메모리에서 즉시 해제


# 비밀번호 삭제 (계정 변경 시)
def reset_stored_password() -> None:
    keyring.delete_password(SERVICE_NAME, USERNAME)
    print("저장된 비밀번호 삭제 완료.")

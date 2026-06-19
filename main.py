import sys
import os
import pyautogui


def resource_path(relative_path: str) -> str:
    """PyInstaller 실행 시와 일반 실행 시 경로를 통일합니다.

    --onefile 빌드 후 실행하면 임시 폴더(_MEIPASS)에 파일이 풀립니다.
    이 함수를 거치면 두 환경 모두에서 올바른 경로를 반환합니다.
    """
    if hasattr(sys, "_MEIPASS"):
        # PyInstaller로 빌드된 실행 파일 환경
        return os.path.join(sys._MEIPASS, relative_path)
    # 일반 Python 실행 환경
    return os.path.join(os.path.abspath("."), relative_path)


def click_save_button() -> None:
    button_img = resource_path("images/save_button.png")
    location = pyautogui.locateCenterOnScreen(button_img, confidence=0.9)
    if location:
        pyautogui.click(location)
        print("저장 버튼 클릭 완료.")
    else:
        print("저장 버튼을 찾지 못했습니다.")


if __name__ == "__main__":
    click_save_button()

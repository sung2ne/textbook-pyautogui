from pyvirtualdisplay import Display
import pyautogui


def run_with_virtual_display() -> None:
    """Linux 서버에서 가상 디스플레이를 띄우고 PyAutoGUI를 실행합니다."""
    display = Display(visible=False, size=(1920, 1080))
    display.start()

    try:
        # 여기서부터 pyautogui 정상 동작
        screenshot = pyautogui.screenshot()
        screenshot.save("server_screenshot.png")
        print(f"화면 크기: {pyautogui.size()}")
    finally:
        display.stop()


if __name__ == "__main__":
    run_with_virtual_display()

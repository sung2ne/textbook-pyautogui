import time
import traceback
import pyautogui
import requests  # pip install requests

SLACK_WEBHOOK_URL = "https://hooks.slack.com/services/YOUR/WEBHOOK/URL"

def send_slack_alert(message: str, screenshot_path: str | None = None) -> None:
    """Slack으로 알림을 보냅니다 (실패해도 무시)."""
    try:
        payload = {
            "text": f":robot_face: *자동화 오류 알림*\n{message}"
        }
        requests.post(SLACK_WEBHOOK_URL, json=payload, timeout=5)
    except Exception:
        pass   # 알림 실패는 자동화 자체를 중단시키지 않음


def save_debug_screenshot(prefix: str = "error") -> str:
    """에러 발생 시점의 화면을 저장하고 경로를 반환합니다."""
    path = f"{prefix}_{int(time.time())}.png"
    pyautogui.screenshot(path)
    return path


def run_with_recovery(task_fn, max_retries: int = 3) -> bool:
    """
    자동화 작업을 실행하고, 실패 시 재시도합니다.
    FailSafeException은 즉시 재발생시킵니다.
    """
    for attempt in range(1, max_retries + 1):
        try:
            task_fn()
            return True

        except pyautogui.FailSafeException:
            # 긴급 중단 — 절대 무시하지 않음
            raise

        except pyautogui.ImageNotFoundException as e:
            screenshot = save_debug_screenshot("img_not_found")
            msg = f"이미지 인식 실패 (시도 {attempt}/{max_retries})\n{e}\n스크린샷: {screenshot}"
            print(f"[경고] {msg}")
            if attempt == max_retries:
                send_slack_alert(msg)
            time.sleep(2 ** attempt)   # 지수 백오프: 2초, 4초, 8초

        except Exception as e:
            screenshot = save_debug_screenshot("unexpected_error")
            msg = f"예상치 못한 오류 (시도 {attempt}/{max_retries})\n{traceback.format_exc()}\n스크린샷: {screenshot}"
            print(f"[오류] {msg}")
            if attempt == max_retries:
                send_slack_alert(msg)
            time.sleep(3)

    return False


# 사용 예
def my_automation_task():
    pyautogui.click(pyautogui.locateCenterOnScreen("start.png", confidence=0.9))
    time.sleep(1)
    pyautogui.typewrite("hello", interval=0.05)

if __name__ == "__main__":
    success = run_with_recovery(my_automation_task, max_retries=3)
    print("성공" if success else "최종 실패 — 로그 확인 필요")

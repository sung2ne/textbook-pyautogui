import pyautogui
import yaml
import time
import logging
from pathlib import Path
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.2


def load_test_cases(yaml_path: str) -> dict:
    with open(yaml_path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def execute_action(action: dict) -> None:
    """단일 액션을 실행합니다."""
    act = action["action"]

    if act == "find_and_click":
        deadline = time.time() + 10
        while time.time() < deadline:
            try:
                loc = pyautogui.locateCenterOnScreen(action["image"], confidence=0.85)
                if loc:
                    pyautogui.click(loc)
                    return
            except pyautogui.ImageNotFoundException:
                pass
            time.sleep(0.5)
        raise RuntimeError(f"이미지 찾기 실패: {action['image']}")

    elif act == "type_text":
        import pyperclip
        pyperclip.copy(action["text"])
        pyautogui.hotkey("ctrl", "v")

    elif act == "wait":
        time.sleep(float(action["seconds"]))

    elif act == "press_key":
        pyautogui.press(action["key"])


def check_assertion(assertion: dict) -> tuple[bool, str]:
    """어설션을 검사하고 (통과여부, 메시지)를 반환합니다."""
    if assertion["assert"] == "image_visible":
        try:
            loc = pyautogui.locateOnScreen(
                assertion["image"],
                confidence=assertion.get("confidence", 0.85),
            )
            if loc:
                return True, f"PASS: {assertion['message']}"
        except pyautogui.ImageNotFoundException:
            pass
        return False, f"FAIL: {assertion['message']}"
    return False, f"FAIL: 알 수 없는 어설션 타입: {assertion['assert']}"


def run_test_case(tc: dict) -> dict:
    """단일 테스트 케이스를 실행하고 결과를 반환합니다."""
    result = {
        "id":        tc["id"],
        "name":      tc["name"],
        "status":    "PASS",
        "messages":  [],
        "screenshot": None,
        "duration":  0,
    }
    start_time = time.time()

    try:
        for action in tc.get("when", []):
            execute_action(action)

        for assertion in tc.get("then", []):
            passed, msg = check_assertion(assertion)
            result["messages"].append(msg)
            if not passed:
                result["status"] = "FAIL"

    except Exception as e:
        result["status"] = "ERROR"
        result["messages"].append(f"실행 오류: {e}")

    finally:
        result["duration"] = round(time.time() - start_time, 2)
        if result["status"] != "PASS":
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = f"logs/screenshots/{tc['id']}_{ts}.png"
            Path("logs/screenshots").mkdir(parents=True, exist_ok=True)
            pyautogui.screenshot(path)
            result["screenshot"] = path

    return result


def run_all(yaml_path: str) -> list[dict]:
    suite   = load_test_cases(yaml_path)
    cases   = suite.get("test_cases", [])
    results = []

    logger.info(f"테스트 시작: {suite.get('app', '')} — {len(cases)}개 케이스")

    for tc in cases:
        logger.info(f"[{tc['id']}] {tc['name']} 실행 중...")
        result = run_test_case(tc)
        results.append(result)
        status_icon = "O" if result["status"] == "PASS" else "X"
        logger.info(f"  {status_icon} {result['status']} ({result['duration']}s)")

    return results


if __name__ == "__main__":
    import json
    results = run_all("tests/test_cases.yaml")
    print(json.dumps(results, ensure_ascii=False, indent=2))

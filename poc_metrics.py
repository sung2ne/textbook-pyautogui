import time
import pyautogui

# PoC 단계에서 처리 시간과 성공률을 측정합니다
results = {"success": 0, "failure": 0, "times": []}

def process_one_item(item_image: str) -> bool:
    start = time.time()
    try:
        loc = pyautogui.locateCenterOnScreen(item_image, confidence=0.9)
        if loc:
            pyautogui.click(loc)
            results["success"] += 1
            results["times"].append(time.time() - start)
            return True
    except pyautogui.ImageNotFoundException:
        pass
    results["failure"] += 1
    return False

# 100건 처리 후
total = results["success"] + results["failure"]
if total:
    avg_time = sum(results["times"]) / len(results["times"])
    success_rate = results["success"] / total * 100
    print(f"성공률: {success_rate:.1f}%, 평균 처리 시간: {avg_time:.2f}초")
    print(f"예상 월간 절감: {avg_time * total * 20:.0f}초 ({avg_time * total * 20 / 3600:.1f}시간)")

import pyautogui
import base64
from openai import OpenAI

client = OpenAI()


def get_screenshot_b64() -> str:
    """현재 화면을 캡처해 base64로 반환합니다."""
    screenshot = pyautogui.screenshot()
    import io
    buf = io.BytesIO()
    screenshot.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode()


def ask_llm_what_to_do(screenshot_b64: str, goal: str) -> str:
    """LLM에게 스크린샷을 보여주고 다음 행동을 물어봅니다."""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": f"목표: {goal}\n화면을 보고 다음 행동을 JSON으로 알려줘. {{\"action\": \"click\", \"x\": 100, \"y\": 200}}"},
                    {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{screenshot_b64}"}},
                ],
            }
        ],
    )
    return response.choices[0].message.content


# 개념적 흐름 (실제 실행 전 안전장치 필요)
screenshot = get_screenshot_b64()
action_json = ask_llm_what_to_do(screenshot, "저장 버튼을 클릭해줘")
print(f"LLM 결정: {action_json}")
# → {"action": "click", "x": 850, "y": 430}

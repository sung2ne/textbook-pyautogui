import io
import json
import time
import base64
import logging
import pyautogui
from openai import OpenAI
from typing import Optional

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger(__name__)

client = OpenAI()

# 안전 설정
pyautogui.FAILSAFE = True
pyautogui.PAUSE    = 0.3


def capture_screenshot() -> tuple[str, int, int]:
    """현재 화면을 캡처해 (base64 문자열, 너비, 높이)를 반환합니다."""
    screenshot = pyautogui.screenshot()
    w, h = screenshot.size

    buf = io.BytesIO()
    # 해상도를 절반으로 줄여 API 비용 절감
    resized = screenshot.resize((w // 2, h // 2))
    resized.save(buf, format="PNG")

    b64 = base64.b64encode(buf.getvalue()).decode()
    return b64, w, h


def ask_vision_llm(screenshot_b64: str, goal: str, step: int) -> Optional[dict]:
    """GPT-4o에게 화면을 보여주고 다음 액션을 JSON으로 요청합니다.

    Returns:
        {"action": "click", "x": 100, "y": 200, "reason": "저장 버튼"}
        {"action": "type", "text": "hello", "reason": "검색창 입력"}
        {"action": "hotkey", "keys": "enter", "reason": "검색 실행"}
        {"action": "done", "reason": "작업 완료"}
        None: 파싱 실패
    """
    prompt = (
        f"현재 단계: {step}\n"
        f"최종 목표: {goal}\n\n"
        "화면을 분석하고 다음 액션을 JSON 형식으로만 답하세요.\n"
        "형식 예시:\n"
        '{"action": "click", "x": 850, "y": 430, "reason": "저장 버튼 클릭"}\n'
        '{"action": "type", "text": "hello world", "reason": "검색어 입력"}\n'
        '{"action": "hotkey", "keys": "ctrl+s", "reason": "저장 단축키"}\n'
        '{"action": "done", "reason": "모든 작업 완료"}\n\n'
        "주의: JSON 외에 다른 텍스트를 출력하지 마세요.\n"
        "화면 크기의 절반 해상도 이미지이므로 좌표는 2배로 환산하세요."
    )

    response = client.chat.completions.create(
        model="gpt-4o",
        max_tokens=200,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/png;base64,{screenshot_b64}",
                            "detail": "high",
                        },
                    },
                ],
            }
        ],
    )

    raw = response.choices[0].message.content.strip()
    logger.debug("LLM 응답: %s", raw)

    try:
        # 코드 블록 제거 후 JSON 파싱
        raw = raw.removeprefix("

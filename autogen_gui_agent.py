import asyncio
import io
import base64
import pyautogui

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_core.tools import FunctionTool


# GUI 함수 정의 (일반 함수 — async 불필요)

def gui_click(x: int, y: int) -> str:
    """화면의 (x, y) 좌표를 클릭합니다.

    Args:
        x: 클릭할 X 좌표
        y: 클릭할 Y 좌표
    """
    pyautogui.click(x, y)
    return f"클릭 완료: ({x}, {y})"


def gui_type(text: str) -> str:
    """현재 포커스된 입력창에 텍스트를 입력합니다.

    Args:
        text: 입력할 텍스트
    """
    pyautogui.typewrite(text, interval=0.05)
    return f"입력 완료: '{text}'"


def gui_screenshot() -> str:
    """현재 화면을 캡처해 base64 PNG로 반환합니다."""
    screenshot = pyautogui.screenshot()
    buf = io.BytesIO()
    screenshot.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode()
    return f"스크린샷 촬영 완료 (크기: {screenshot.size[0]}x{screenshot.size[1]})"


def gui_hotkey(keys: str) -> str:
    """단축키를 입력합니다. 예: 'ctrl+s', 'alt+f4'

    Args:
        keys: '+' 로 구분된 키 조합
    """
    key_list = keys.split("+")
    pyautogui.hotkey(*key_list)
    return f"단축키 입력 완료: {keys}"


# FunctionTool로 래핑
gui_tools = [
    FunctionTool(gui_click,       description="화면 좌표 클릭"),
    FunctionTool(gui_type,        description="텍스트 입력"),
    FunctionTool(gui_screenshot,  description="스크린샷 촬영"),
    FunctionTool(gui_hotkey,      description="단축키 입력"),
]


async def run_gui_agent(task: str) -> None:
    """GUI 에이전트를 실행합니다."""
    model_client = OpenAIChatCompletionClient(model="gpt-4o")

    assistant = AssistantAgent(
        name="gui_assistant",
        model_client=model_client,
        tools=gui_tools,
        system_message=(
            "당신은 GUI 자동화 전문가입니다. "
            "제공된 GUI 도구를 사용해 사용자의 요청을 단계적으로 수행하세요. "
            "각 단계를 실행하기 전에 무엇을 할지 설명하세요."
        ),
    )

    # 단일 에이전트 실행
    await Console(assistant.run_stream(task=task))
    await model_client.close()


if __name__ == "__main__":
    asyncio.run(run_gui_agent(
        "메모장을 열고 'Hello, AutoGen!'을 입력한 뒤 Ctrl+S로 저장해줘."
    ))

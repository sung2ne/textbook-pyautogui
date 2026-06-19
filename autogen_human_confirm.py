import asyncio
from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_core.tools import FunctionTool
import pyautogui


def gui_click(x: int, y: int) -> str:
    """화면 좌표 클릭."""
    pyautogui.click(x, y)
    return f"클릭: ({x}, {y})"


async def run_with_human() -> None:
    model_client = OpenAIChatCompletionClient(model="gpt-4o")

    assistant = AssistantAgent(
        name="planner",
        model_client=model_client,
        tools=[FunctionTool(gui_click, description="화면 좌표 클릭")],
        system_message="GUI 작업 계획을 세우고 실행하세요. 완료 시 'DONE'을 말하세요.",
    )

    # 사람이 직접 승인 입력 (human_input_mode="ALWAYS")
    user_proxy = UserProxyAgent(
        name="human",
        input_func=input,  # 실제 터미널 입력
    )

    termination = TextMentionTermination("DONE")
    team = RoundRobinGroupChat(
        [assistant, user_proxy],
        termination_condition=termination,
    )

    await Console(team.run_stream(task="화면 중앙을 클릭해줘."))
    await model_client.close()


if __name__ == "__main__":
    asyncio.run(run_with_human())

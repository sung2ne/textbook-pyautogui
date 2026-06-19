import io
import base64
import pyautogui
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate


@tool
def click_at(x: int, y: int) -> str:
    """지정한 화면 좌표 (x, y)를 클릭합니다.

    Args:
        x: 클릭할 X 좌표 (픽셀)
        y: 클릭할 Y 좌표 (픽셀)

    Returns:
        클릭 완료 메시지
    """
    pyautogui.click(x, y)
    return f"({x}, {y}) 클릭 완료."


@tool
def type_text(text: str) -> str:
    """현재 포커스된 입력창에 텍스트를 입력합니다.

    Args:
        text: 입력할 텍스트

    Returns:
        입력 완료 메시지
    """
    pyautogui.typewrite(text, interval=0.05)
    return f"텍스트 입력 완료: '{text}'"


@tool
def press_key(key: str) -> str:
    """키보드 키를 누릅니다. (예: enter, tab, escape, ctrl+s)

    Args:
        key: 누를 키 이름

    Returns:
        키 입력 완료 메시지
    """
    if "+" in key:
        keys = key.split("+")
        pyautogui.hotkey(*keys)
    else:
        pyautogui.press(key)
    return f"키 입력 완료: '{key}'"


@tool
def take_screenshot() -> str:
    """현재 화면을 캡처해 base64 인코딩 문자열로 반환합니다.

    Returns:
        스크린샷의 base64 문자열 (data URI 형식)
    """
    screenshot = pyautogui.screenshot()
    buf = io.BytesIO()
    screenshot.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode()
    return f"data:image/png;base64,{b64}"


@tool
def get_screen_size() -> str:
    """현재 화면 크기(가로 x 세로)를 반환합니다.

    Returns:
        화면 크기 문자열
    """
    w, h = pyautogui.size()
    return f"화면 크기: {w}x{h}"


# 등록할 도구 목록
gui_tools = [click_at, type_text, press_key, take_screenshot, get_screen_size]


def build_gui_agent() -> AgentExecutor:
    """GUI 도구를 갖춘 LangChain 에이전트를 생성합니다."""
    llm = ChatOpenAI(model="gpt-4o", temperature=0)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "당신은 GUI 자동화 전문 에이전트입니다. 제공된 도구를 사용해 사용자의 요청을 수행하세요."),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])

    agent = create_tool_calling_agent(llm, gui_tools, prompt)
    return AgentExecutor(agent=agent, tools=gui_tools, verbose=True)


def main() -> None:
    agent_executor = build_gui_agent()

    # 자연어 명령 실행
    result = agent_executor.invoke({
        "input": "현재 화면 크기를 알려주고, 화면 중앙을 클릭해줘."
    })
    print(f"\n최종 답변: {result['output']}")


if __name__ == "__main__":
    main()

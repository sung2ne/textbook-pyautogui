from langchain_core.tools import Tool
import pyautogui


def _move_to(coords_str: str) -> str:
    """'x,y' 형식의 문자열로 마우스를 이동합니다."""
    x, y = map(int, coords_str.split(","))
    pyautogui.moveTo(x, y, duration=0.3)
    return f"마우스 이동: ({x}, {y})"


move_tool = Tool(
    name="move_mouse",
    func=_move_to,
    description="마우스 커서를 지정 좌표로 이동합니다. 입력 형식: 'x,y'",
)

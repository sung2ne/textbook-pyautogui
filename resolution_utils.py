import pyautogui
from dataclasses import dataclass

@dataclass
class ResolutionConfig:
    """기준 해상도에서 측정한 좌표를 현재 해상도로 변환합니다."""
    base_width: int = 1920
    base_height: int = 1080

    def scale(self, x: int, y: int) -> tuple[int, int]:
        """기준 해상도 좌표를 현재 해상도 좌표로 변환합니다."""
        current_w, current_h = pyautogui.size()
        scaled_x = int(x * current_w / self.base_width)
        scaled_y = int(y * current_h / self.base_height)
        return scaled_x, scaled_y

    def click(self, x: int, y: int) -> None:
        """기준 해상도 좌표를 변환해 클릭합니다."""
        sx, sy = self.scale(x, y)
        pyautogui.click(sx, sy)
        print(f"클릭: 기준({x}, {y}) → 현재({sx}, {sy})")

    def move(self, x: int, y: int, duration: float = 0.3) -> None:
        """기준 해상도 좌표를 변환해 마우스를 이동합니다."""
        sx, sy = self.scale(x, y)
        pyautogui.moveTo(sx, sy, duration=duration)


# 사용 예 — 1920×1080 기준으로 측정한 좌표 그대로 사용
rc = ResolutionConfig(base_width=1920, base_height=1080)

# 어느 해상도에서 실행해도 비례적으로 올바른 위치를 클릭
rc.click(960, 540)    # 기준 해상도 중앙 → 현재 해상도 중앙
rc.click(1800, 50)    # 기준 우상단 → 현재 해상도 우상단 근처

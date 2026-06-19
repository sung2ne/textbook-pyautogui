from enum import Enum
from typing import Callable
import pyautogui


class RiskLevel(Enum):
    SAFE    = "safe"       # 언제든 실행 가능
    CAUTION = "caution"    # 로그 남기고 실행
    DANGER  = "danger"     # 사람 승인 필요


# 액션별 위험도 정의
ACTION_RISK = {
    "screenshot":  RiskLevel.SAFE,
    "move_mouse":  RiskLevel.SAFE,
    "click":       RiskLevel.CAUTION,
    "type_text":   RiskLevel.CAUTION,
    "hotkey":      RiskLevel.CAUTION,
    "file_delete": RiskLevel.DANGER,
    "send_email":  RiskLevel.DANGER,
    "form_submit": RiskLevel.DANGER,
}

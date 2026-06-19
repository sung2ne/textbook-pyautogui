import ctypes

def set_dpi_aware() -> None:
    """
    Windows에서 DPI 스케일링 문제를 해결합니다.
    스크립트 최상단에서 가장 먼저 호출해야 합니다.
    """
    try:
        # PROCESS_PER_MONITOR_DPI_AWARE (값 2)
        # 모니터별 DPI를 정확히 인식합니다.
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
        print("DPI 인식 설정 완료: Per-Monitor DPI Aware")
    except AttributeError:
        # Windows 8.1 미만 — SetProcessDpiAwareness 없음
        try:
            ctypes.windll.user32.SetProcessDPIAware()
            print("DPI 인식 설정 완료: System DPI Aware (구형 방식)")
        except AttributeError:
            print("DPI 설정 불가 (비 Windows 환경)")

# import pyautogui 이전에 호출해야 함
set_dpi_aware()

import pyautogui  # noqa: E402

# 이제 size()가 물리 해상도를 반환합니다.
w, h = pyautogui.size()
print(f"화면 크기: {w} x {h}")   # 1920 x 1080 (DPI 설정 전: 1536 x 864였을 것)

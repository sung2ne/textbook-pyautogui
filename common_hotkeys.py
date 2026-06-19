import pyautogui

# ── 편집 ──────────────────────────────────────────
pyautogui.hotkey("ctrl", "a")           # 전체 선택
pyautogui.hotkey("ctrl", "c")           # 복사
pyautogui.hotkey("ctrl", "x")           # 잘라내기
pyautogui.hotkey("ctrl", "v")           # 붙여넣기
pyautogui.hotkey("ctrl", "z")           # 실행 취소
pyautogui.hotkey("ctrl", "y")           # 다시 실행

# ── 파일 ──────────────────────────────────────────
pyautogui.hotkey("ctrl", "s")           # 저장
pyautogui.hotkey("ctrl", "shift", "s")  # 다른 이름으로 저장
pyautogui.hotkey("ctrl", "n")           # 새 파일/창
pyautogui.hotkey("ctrl", "o")           # 열기
pyautogui.hotkey("ctrl", "w")           # 닫기

# ── 브라우저 ──────────────────────────────────────
pyautogui.hotkey("ctrl", "t")           # 새 탭
pyautogui.hotkey("ctrl", "r")           # 새로고침
pyautogui.hotkey("ctrl", "l")           # 주소창 포커스
pyautogui.hotkey("alt", "left")         # 뒤로 가기
pyautogui.hotkey("alt", "right")        # 앞으로 가기

# ── 텍스트 선택 ───────────────────────────────────
pyautogui.hotkey("ctrl", "shift", "end")    # 끝까지 선택
pyautogui.hotkey("ctrl", "shift", "home")   # 처음까지 선택
pyautogui.hotkey("shift", "end")            # 줄 끝까지 선택

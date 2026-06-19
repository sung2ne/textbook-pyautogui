import pyautogui

# 기본: OK / Cancel 두 버튼
result = pyautogui.confirm(
    text="300개 파일을 일괄 처리합니다. 계속하시겠습니까?",
    title="일괄 처리 확인"
)
print(f"선택: {result}")   # 'OK' 또는 'Cancel'

if result == 'OK':
    print("처리 시작...")
else:
    print("취소됨.")

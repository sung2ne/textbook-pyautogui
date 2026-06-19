import pyautogui

# 확인 버튼 하나짜리 알림
# 반환값: 항상 'OK' 문자열
result = pyautogui.alert(
    text="작업이 완료되었습니다.",
    title="완료",
    button="확인"
)
print(f"반환값: {result}")   # 'OK' 또는 button에 지정한 문자열

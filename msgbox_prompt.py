import pyautogui

# 텍스트 입력 다이얼로그
# 반환값: 입력한 문자열, 취소하거나 X로 닫으면 None
result = pyautogui.prompt(
    text="처리할 파일의 경로를 입력하세요:",
    title="파일 경로",
    default="C:\\Users\\user\\Documents"   # 기본값 (입력 필드에 미리 채워짐)
)

if result is None:
    print("취소됨.")
elif result.strip() == "":
    print("입력값이 없습니다.")
else:
    print(f"입력받은 경로: {result}")
    # 이후 자동화 로직에서 result 사용

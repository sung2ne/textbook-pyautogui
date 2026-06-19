import pyautogui

# 마스킹(*) 처리된 입력 다이얼로그를 표시합니다.
# 사용자가 입력한 문자열을 반환하고, 취소하면 None을 반환합니다.
password = pyautogui.password(
    text="관리자 비밀번호를 입력하세요:",
    title="인증",
    default="",
    mask="*"
)

if password is None:
    print("취소됨. 자동화 중단.")
else:
    print("비밀번호 수신 완료 (길이만 확인):", len(password))
    # 실제 비밀번호 값을 로그에 출력하지 않습니다.

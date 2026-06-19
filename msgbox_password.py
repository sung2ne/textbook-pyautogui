import pyautogui

# 입력 내용이 * * * 로 마스킹됨
pwd = pyautogui.password(
    text="시스템 비밀번호를 입력하세요:",
    title="인증",
    default="",
    mask="*"   # 마스크 문자 (기본값 '*')
)

if pwd is None:
    print("인증 취소됨.")
else:
    print(f"비밀번호 길이: {len(pwd)}자리")
    # pwd를 실제 인증 로직에 전달

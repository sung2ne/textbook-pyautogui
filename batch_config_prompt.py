import pyautogui

def get_config() -> dict | None:
    """자동화 실행 전 필요한 설정값을 다이얼로그로 수집합니다."""
    target_url = pyautogui.prompt("대상 URL을 입력하세요:", title="설정 (1/3)", default="https://")
    if target_url is None:
        return None

    username = pyautogui.prompt("계정 아이디:", title="설정 (2/3)")
    if username is None:
        return None

    password = pyautogui.password("비밀번호:", title="설정 (3/3)")
    if password is None:
        return None

    return {"url": target_url, "username": username, "password": password}


config = get_config()
if config:
    print(f"설정 완료: URL={config['url']}, 계정={config['username']}")
    # 이후 자동화 시작
else:
    print("설정이 취소됐습니다.")

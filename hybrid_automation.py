import time
import os
import pyautogui
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ─────────────────────────────────────────────
# 1단계: Selenium으로 웹 로그인 및 파일 다운로드
# ─────────────────────────────────────────────
def web_login_and_download(url: str, user: str, pw: str) -> str:
    """로그인 후 데이터를 CSV로 다운로드하고 파일 경로를 반환합니다."""
    options = webdriver.ChromeOptions()
    download_dir = os.path.expanduser("~/Downloads/automation")
    os.makedirs(download_dir, exist_ok=True)
    options.add_experimental_option("prefs", {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
    })

    driver = webdriver.Chrome(options=options)
    driver.get(url)

    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.ID, "username")))
    driver.find_element(By.ID, "username").send_keys(user)
    driver.find_element(By.ID, "password").send_keys(pw)
    driver.find_element(By.CSS_SELECTOR, "button[type=submit]").click()

    # 다운로드 버튼 클릭
    wait.until(EC.element_to_be_clickable((By.ID, "export-csv"))).click()
    time.sleep(3)   # 다운로드 완료 대기
    driver.quit()

    # 가장 최근에 다운로드된 CSV 찾기
    files = sorted(
        [f for f in os.listdir(download_dir) if f.endswith(".csv")],
        key=lambda f: os.path.getmtime(os.path.join(download_dir, f)),
        reverse=True
    )
    return os.path.join(download_dir, files[0])


# ─────────────────────────────────────────────
# 2단계: PyAutoGUI로 데스크톱 앱에 데이터 입력
# ─────────────────────────────────────────────
def desktop_app_import(csv_path: str) -> bool:
    """데스크톱 앱을 열고 CSV를 임포트합니다."""
    import subprocess
    import csv

    # 레거시 앱 실행
    subprocess.Popen(["C:/Program Files/LegacyApp/app.exe"])
    time.sleep(3)

    # 앱 로딩 완료 대기
    try:
        location = None
        deadline = time.time() + 15
        while time.time() < deadline:
            try:
                location = pyautogui.locateCenterOnScreen(
                    "app_ready.png", confidence=0.88
                )
                if location:
                    break
            except pyautogui.ImageNotFoundException:
                time.sleep(0.5)
        if not location:
            return False
    except Exception:
        return False

    # 파일 → 가져오기 메뉴
    pyautogui.hotkey("alt", "f")
    time.sleep(0.3)
    pyautogui.press("i")   # 가져오기(Import) 단축키
    time.sleep(1)

    # 파일 경로 입력 다이얼로그
    pyautogui.typewrite(csv_path, interval=0.03)
    pyautogui.press("enter")
    time.sleep(2)

    # 완료 확인
    try:
        pyautogui.locateCenterOnScreen("import_success.png", confidence=0.9)
        return True
    except pyautogui.ImageNotFoundException:
        return False


# ─────────────────────────────────────────────
# 전체 흐름 실행
# ─────────────────────────────────────────────
if __name__ == "__main__":
    csv_file = web_login_and_download(
        url="https://intranet.example.com",
        user="myuser",
        pw="mypassword"
    )
    print(f"다운로드 완료: {csv_file}")

    success = desktop_app_import(csv_file)
    print("데스크톱 앱 임포트:", "성공" if success else "실패")

import pyautogui
import time
import logging
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

# ── 설정 ──────────────────────────────────────────────────────────
LOGIN_URL   = "https://example-internal.company.com/login"
FORM_URL    = "https://example-internal.company.com/legacy-form"
USERNAME    = "your_username"
PASSWORD    = "your_password"

LEGACY_FIELD_IMG = "assets/legacy_input_field.png"   # 레거시 폼 입력 필드 스크린샷
CONFIDENCE       = 0.85

# ── 로깅 ──────────────────────────────────────────────────────────
Path("logs").mkdir(exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("logs/hybrid_form.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.2


def create_driver() -> webdriver.Chrome:
    """Chrome WebDriver를 생성합니다."""
    options = webdriver.ChromeOptions()
    # 브라우저 창이 보여야 PyAutoGUI가 화면을 인식 가능
    # headless 모드는 사용하지 않음
    options.add_argument("--window-size=1280,900")
    options.add_argument("--window-position=0,0")

    service = Service(ChromeDriverManager().install())
    driver  = webdriver.Chrome(service=service, options=options)
    return driver


def selenium_login(driver: webdriver.Chrome) -> None:
    """Selenium으로 로그인합니다."""
    driver.get(LOGIN_URL)
    wait = WebDriverWait(driver, 10)

    username_field = wait.until(EC.presence_of_element_located((By.ID, "username")))
    username_field.send_keys(USERNAME)

    password_field = driver.find_element(By.ID, "password")
    password_field.send_keys(PASSWORD)

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    wait.until(EC.url_changes(LOGIN_URL))
    logger.info("로그인 완료")


def navigate_to_form(driver: webdriver.Chrome) -> None:
    """폼 페이지로 이동합니다."""
    driver.get(FORM_URL)
    time.sleep(2)   # 페이지 로딩 대기
    logger.info(f"폼 페이지 이동: {FORM_URL}")


def fill_legacy_field_with_pyautogui(value: str) -> bool:
    """PyAutoGUI로 레거시 폼 필드에 값을 입력합니다."""
    deadline = time.time() + 10
    while time.time() < deadline:
        try:
            field = pyautogui.locateCenterOnScreen(LEGACY_FIELD_IMG, confidence=CONFIDENCE)
            if field:
                pyautogui.click(field)
                time.sleep(0.3)
                pyautogui.hotkey("ctrl", "a")
                pyautogui.typewrite(value, interval=0.05)
                logger.info(f"레거시 필드 입력 완료: '{value}'")
                return True
        except pyautogui.ImageNotFoundException:
            pass
        time.sleep(0.5)
    logger.error("레거시 필드를 찾지 못했습니다.")
    return False


def selenium_submit(driver: webdriver.Chrome) -> None:
    """Selenium으로 제출 버튼을 클릭합니다."""
    wait = WebDriverWait(driver, 10)
    submit_btn = wait.until(EC.element_to_be_clickable((By.ID, "submit-btn")))
    submit_btn.click()
    time.sleep(1)
    logger.info("폼 제출 완료")


def run_hybrid_form(data: dict) -> None:
    driver = create_driver()
    try:
        selenium_login(driver)
        navigate_to_form(driver)

        # Selenium으로 처리 가능한 일반 필드
        driver.find_element(By.ID, "name").send_keys(data.get("name", ""))
        driver.find_element(By.ID, "email").send_keys(data.get("email", ""))

        # PyAutoGUI로 처리해야 하는 레거시 필드
        fill_legacy_field_with_pyautogui(data.get("legacy_value", ""))

        selenium_submit(driver)
        logger.info("전체 폼 입력 완료")

    except Exception as e:
        logger.error(f"오류 발생: {e}")
        pyautogui.screenshot(f"logs/error_{int(time.time())}.png")
        raise
    finally:
        time.sleep(2)
        driver.quit()


if __name__ == "__main__":
    sample_data = {
        "name": "홍길동",
        "email": "hong@example.com",
        "legacy_value": "12345",
    }
    run_hybrid_form(sample_data)

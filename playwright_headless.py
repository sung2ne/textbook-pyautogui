from playwright.sync_api import sync_playwright


def scrape_data() -> None:
    """GUI 없이 브라우저를 제어합니다. Docker에서도 정상 동작합니다."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")

        title = page.title()
        print(f"페이지 제목: {title}")

        # 클릭, 입력, 스크린샷 모두 가능
        page.screenshot(path="screenshot.png")
        browser.close()


if __name__ == "__main__":
    scrape_data()

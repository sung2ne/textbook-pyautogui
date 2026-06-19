from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pyautogui

# 웹 로그인은 Selenium이 더 빠르고 안정적
driver = webdriver.Chrome()
driver.get("https://example.com/login")
driver.find_element(By.ID, "username").send_keys("myuser")
driver.find_element(By.ID, "password").send_keys("secret")
driver.find_element(By.CSS_SELECTOR, "button[type=submit]").click()

# 로그인 후 데스크톱 앱이 열리는 경우 PyAutoGUI로 이어서 처리
time.sleep(3)
pyautogui.click(pyautogui.locateCenterOnScreen("app_icon.png", confidence=0.9))

import pyautogui
import time

print("브라우저 창을 클릭한 뒤 3초 뒤에 스크롤을 시작합니다.")
time.sleep(3)

# 천천히 페이지 끝까지 스크롤
for _ in range(20):
    pyautogui.scroll(-3)      # 아래로 3칸씩
    time.sleep(0.3)            # 콘텐츠 로딩 대기

print("스크롤 완료.")

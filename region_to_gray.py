import pyautogui

# 영역 캡처 → 흑백 변환 → 절반 크기로 저장
img = pyautogui.screenshot(region=(0, 0, 800, 600))
result = img.convert('L').resize((400, 300))
result.save("region_gray_small.png")
print(f"최종 이미지 크기: {result.size}, 모드: {result.mode}")

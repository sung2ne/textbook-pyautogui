import pyautogui

# buttons: 버튼 레이블 리스트
result = pyautogui.confirm(
    text="백업 방법을 선택하세요.",
    title="백업",
    buttons=["전체 백업", "변경 파일만", "취소"]
)
print(f"선택: {result}")   # "전체 백업", "변경 파일만", 또는 "취소"

match result:
    case "전체 백업":
        print("전체 백업 실행")
    case "변경 파일만":
        print("변경 파일만 백업")
    case _:
        print("취소 또는 창 닫기")

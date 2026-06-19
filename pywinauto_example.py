# pip install pywinauto
from pywinauto import Application

# 메모장 실행 후 UI 컴포넌트에 직접 접근
app = Application(backend="uia").start("notepad.exe")
notepad = app.window(title_re=".*메모장.*")

# 픽셀 좌표 없이 메뉴 항목 직접 클릭
notepad.menu_select("파일->저장")

# 저장 다이얼로그의 텍스트 필드에 직접 입력
save_dialog = app.window(title="다른 이름으로 저장")
save_dialog.child_window(auto_id="1001").set_text("my_file.txt")
save_dialog.child_window(title="저장").click()

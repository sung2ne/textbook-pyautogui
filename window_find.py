import pygetwindow as gw

# 제목에 '메모장'이 포함된 창 목록
windows = gw.getWindowsWithTitle('메모장')
print(f"찾은 창 수: {len(windows)}")

if windows:
    win = windows[0]
    print(f"제목: {win.title}")
    print(f"위치: ({win.left}, {win.top})")
    print(f"크기: {win.width} x {win.height}")
    print(f"최소화: {win.isMinimized}, 최대화: {win.isMaximized}")

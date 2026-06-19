import pygetwindow as gw

# 현재 포커스된 창
active = gw.getActiveWindow()
if active:
    print(f"현재 활성 창: {active.title}")
    print(f"위치: ({active.left}, {active.top})")
    print(f"크기: {active.width} x {active.height}")

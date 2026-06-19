from screeninfo import get_monitors

monitors = get_monitors()
print(f"모니터 수: {len(monitors)}")

for i, m in enumerate(monitors):
    print(f"\n[모니터 {i}]")
    print(f"  이름:   {m.name}")
    print(f"  위치:   ({m.x}, {m.y})")
    print(f"  크기:   {m.width} x {m.height}")
    print(f"  기본:   {m.is_primary}")

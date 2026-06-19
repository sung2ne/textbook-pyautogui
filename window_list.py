import pygetwindow as gw

# 현재 열린 모든 창 제목 목록
titles = gw.getAllTitles()
for title in titles:
    if title.strip():   # 빈 제목 제외
        print(title)

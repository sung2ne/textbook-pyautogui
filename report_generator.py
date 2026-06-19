import json
from pathlib import Path
from datetime import datetime
from jinja2 import Template

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>GUI 테스트 리포트 — {{ run_date }}</title>
  <style>
    * { box-sizing: border-box; }
    body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
           margin: 0; padding: 2rem; background: #f5f5f5; color: #333; }
    h1 { font-size: 1.5rem; margin-bottom: 0.5rem; }
    .summary { display: flex; gap: 1rem; margin: 1rem 0; }
    .badge { padding: 0.5rem 1.2rem; border-radius: 6px; font-weight: bold; font-size: 1rem; }
    .pass { background: #d1fae5; color: #065f46; }
    .fail { background: #fee2e2; color: #991b1b; }
    .error { background: #fef3c7; color: #92400e; }
    table { width: 100%; border-collapse: collapse; background: white;
            border-radius: 8px; overflow: hidden; box-shadow: 0 1px 4px rgba(0,0,0,0.08); }
    th { background: #1e40af; color: white; padding: 0.75rem 1rem; text-align: left; }
    td { padding: 0.6rem 1rem; border-bottom: 1px solid #e5e7eb; vertical-align: top; }
    tr:last-child td { border-bottom: none; }
    .status-pass { color: #059669; font-weight: bold; }
    .status-fail { color: #dc2626; font-weight: bold; }
    .status-error { color: #d97706; font-weight: bold; }
    .msg-list { margin: 0; padding-left: 1.2rem; font-size: 0.9rem; color: #555; }
    .screenshot-link { font-size: 0.85rem; color: #2563eb; }
  </style>
</head>
<body>
  <h1>GUI 테스트 리포트</h1>
  <p>실행 일시: {{ run_date }} | 앱: {{ app }}</p>

  <div class="summary">
    <div class="badge pass">PASS {{ pass_count }}</div>
    <div class="badge fail">FAIL {{ fail_count }}</div>
    {% if error_count %}<div class="badge error">ERROR {{ error_count }}</div>{% endif %}
    <div class="badge" style="background:#e5e7eb;">총 {{ total }}</div>
  </div>

  <table>
    <thead>
      <tr>
        <th>ID</th>
        <th>이름</th>
        <th>상태</th>
        <th>시간(s)</th>
        <th>메시지</th>
        <th>스크린샷</th>
      </tr>
    </thead>
    <tbody>
    {% for r in results %}
      <tr>
        <td>{{ r.id }}</td>
        <td>{{ r.name }}</td>
        <td class="status-{{ r.status | lower }}">{{ r.status }}</td>
        <td>{{ r.duration }}</td>
        <td>
          <ul class="msg-list">
          {% for msg in r.messages %}<li>{{ msg }}</li>{% endfor %}
          </ul>
        </td>
        <td>
          {% if r.screenshot %}
            <a class="screenshot-link" href="{{ r.screenshot }}">보기</a>
          {% else %}-{% endif %}
        </td>
      </tr>
    {% endfor %}
    </tbody>
  </table>
</body>
</html>"""


def generate_html_report(
    results: list[dict],
    app_name: str = "",
    output_dir: str = "reports",
) -> str:
    """테스트 결과를 HTML 리포트로 생성합니다."""
    Path(output_dir).mkdir(exist_ok=True)

    pass_count  = sum(1 for r in results if r["status"] == "PASS")
    fail_count  = sum(1 for r in results if r["status"] == "FAIL")
    error_count = sum(1 for r in results if r["status"] == "ERROR")

    context = {
        "run_date":    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "app":         app_name,
        "results":     results,
        "pass_count":  pass_count,
        "fail_count":  fail_count,
        "error_count": error_count,
        "total":       len(results),
    }

    html    = Template(HTML_TEMPLATE).render(**context)
    ts      = datetime.now().strftime("%Y%m%d_%H%M%S")
    outfile = f"{output_dir}/report_{ts}.html"

    with open(outfile, "w", encoding="utf-8") as f:
        f.write(html)

    return outfile


# ── 전체 파이프라인 실행 ─────────────────────────────────────────────
if __name__ == "__main__":
    import sys
    sys.path.insert(0, ".")
    from test_runner import run_all

    results     = run_all("tests/test_cases.yaml")
    json_file   = save_results_json(results)
    html_file   = generate_html_report(results, app_name="레거시 생산관리 시스템")

    print(f"\n리포트 생성 완료:")
    print(f"  JSON: {json_file}")
    print(f"  HTML: {html_file}")

    pass_count = sum(1 for r in results if r["status"] == "PASS")
    print(f"\n결과: {pass_count}/{len(results)} PASS")

import calendar
import json
from datetime import date
from pathlib import Path

ANALYSIS_YEAR = 2026
ANALYSIS_START = f"{ANALYSIS_YEAR}-01-01"
OUTPUT_DIR = Path("site")
ENTRY_FILE_NAME = "债务数据框.html"

# 默认演示台账（每个订单1行）
DEFAULT_BASE_ORDERS = [
    {
        "order_id": "ORD-2025-001",
        "creditor": "中国银行",
        "debt_start": "2024-01-15",
        "debt_due": "2027-01-15",
        "current_rate": 4.35,
        "principal_start": 1000000.00,
    },
    {
        "order_id": "ORD-2025-002",
        "creditor": "工商银行",
        "debt_start": "2023-06-01",
        "debt_due": "2027-06-01",
        "current_rate": 3.85,
        "principal_start": 500000.00,
    },
    {
        "order_id": "ORD-2025-003",
        "creditor": "建设银行",
        "debt_start": "2024-03-20",
        "debt_due": "2027-03-20",
        "current_rate": 4.75,
        "principal_start": 2000000.00,
    },
    {
        "order_id": "ORD-2025-004",
        "creditor": "招商银行",
        "debt_start": "2024-09-01",
        "debt_due": "2026-09-01",
        "current_rate": 4.20,
        "principal_start": 400000.00,
    },
    {
        "order_id": "ORD-2025-005",
        "creditor": "农业银行",
        "debt_start": "2024-01-10",
        "debt_due": "2028-01-10",
        "current_rate": 3.95,
        "principal_start": 1200000.00,
    },
]


def month_end_str(year: int, month: int) -> str:
    day = calendar.monthrange(year, month)[1]
    return f"{year}-{month:02d}-{day:02d}"


def build_columns(month: int) -> list[str]:
    return [
    "编号",
        "债权人",
        "债务起始日",
        "债务到期日",
        "当前利率（%）",
        "利率变化的日期",
        "变动后利率（%）",
        "还款日期",
        "还款金额",
        "25年末债务余额",
        f"{month}月末余额\n债务本金",
        "计息起始日",
        "计息结束日",
        "占用天数",
        "计息利率",
        "加权利息",
        "加权本金",
    ]


def build_month_nav(active_page: str) -> str:
    links = []
    for m in range(1, 13):
        file_name = f"债务数据框_{m:02d}月.html"
        cls = "month-link active" if active_page == f"month-{m:02d}" else "month-link"
        links.append(f'<a class="{cls}" href="{file_name}">{m}月</a>')
    cls_summary = "month-link summary-link active" if active_page == "summary" else "month-link summary-link"
    links.append(f'<a class="{cls_summary}" href="债务数据框_汇总.html">汇总分析表</a>')
    cls_monthly_pi = "month-link summary-link active" if active_page == "monthly-pi" else "month-link summary-link"
    links.append(f'<a class="{cls_monthly_pi}" href="债务数据框_分月本息.html">分月-本息</a>')
    return "".join(links)


def build_index_html() -> str:
    target = f"{OUTPUT_DIR.as_posix()}/{ENTRY_FILE_NAME}"
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta http-equiv="refresh" content="0; url={target}">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>债务数据框入口</title>
<style>
  body {{
    margin: 0;
    min-height: 100vh;
    display: grid;
    place-items: center;
    background: linear-gradient(180deg, #e7eef7 0%, #f5f8fd 100%);
    font-family: "Microsoft YaHei", "PingFang SC", sans-serif;
    color: #1f2b3a;
  }}
  .card {{
    width: min(520px, calc(100vw - 32px));
    background: #fff;
    border: 1px solid #d7e2f0;
    border-radius: 14px;
    box-shadow: 0 10px 28px rgba(9, 38, 74, 0.08);
    padding: 24px;
  }}
  h1 {{ margin: 0 0 8px; font-size: 22px; color: #173f73; }}
  p {{ margin: 0 0 14px; font-size: 13px; color: #4e6178; line-height: 1.6; }}
  a {{
    display: inline-block;
    text-decoration: none;
    background: #1b5aa7;
    color: #fff;
    border-radius: 8px;
    padding: 10px 16px;
    font-size: 13px;
  }}
</style>
</head>
<body>
  <div class="card">
    <h1>债务数据框</h1>
    <p>正在进入应用入口。如果未自动跳转，请点击下方按钮。</p>
    <a href="{target}">进入债务数据框</a>
  </div>
</body>
</html>
"""


def build_summary_html() -> str:
    nav_html = build_month_nav("summary")
    base_storage_key = f"debtBaseOrdersV1_{ANALYSIS_YEAR}"
    event_storage_key = f"debtOrderEventsV3_{ANALYSIS_YEAR}"
    legacy_event_keys = [f"debtOrderEventsV2_{ANALYSIS_YEAR}_{m:02d}" for m in range(1, 13)]
    default_base_orders_json = json.dumps(DEFAULT_BASE_ORDERS, ensure_ascii=False)
    # 生成每个月的月末日期列表
    month_ends = [month_end_str(ANALYSIS_YEAR, m) for m in range(1, 13)]
    month_ends_json = json.dumps(month_ends, ensure_ascii=False)
    btn_style_copy  = "cursor:pointer;padding:5px 12px;border-radius:6px;border:1px solid #c3d5ec;background:#f0f5ff;color:#1b3d6b;font-size:12px;"
    btn_style_excel = "cursor:pointer;padding:5px 12px;border-radius:6px;border:1px solid #1b7a1b;background:#eafaea;color:#1a4d1a;font-size:12px;"
    btn_style_csv   = "cursor:pointer;padding:5px 12px;border-radius:6px;border:1px solid #b8860b;background:#fffae8;color:#7a5000;font-size:12px;"
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>债务汇总分析表（{ANALYSIS_YEAR}年）</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: 'Microsoft YaHei', 'PingFang SC', sans-serif; background: #eef3fb; color: #1a2d44; font-size: 13px; }}
  .page {{ max-width: 1100px; margin: 0 auto; padding: 24px 12px 40px; }}
  h1 {{ font-size: 20px; font-weight: 700; color: #1b3d6b; margin-bottom: 6px; }}
  .desc {{ font-size: 12px; color: #4e6178; margin-bottom: 14px; }}
  .month-nav {{ overflow-x: auto; background:#fff; border:1px solid #d7e2f0; border-radius:12px;
    box-shadow:0 6px 18px rgba(9,38,74,0.08); padding:12px; margin-bottom:12px; }}
  .month-nav-title {{ font-size:12px; color:#4e6178; margin-bottom:8px; }}
  .month-links {{ display:flex; flex-wrap:wrap; gap:8px; }}
  .month-link {{ text-decoration:none; border:1px solid #c3d5ec; color:#2b4e74; background:#f5f9ff;
    border-radius:8px; padding:5px 10px; font-size:12px; }}
  .month-link.active {{ background:#1b5aa7; color:#fff; border-color:#1b5aa7; }}
  .month-link.summary-link {{ background:#fff7e6; border-color:#e6a800; color:#7a5000; }}
  .month-link.summary-link.active {{ background:#e6a800; color:#fff; border-color:#e6a800; }}
  .summary-wrap {{ overflow-x:auto; background:#fff; border:1px solid #d7e2f0; border-radius:12px;
    box-shadow:0 6px 18px rgba(9,38,74,0.08); padding:16px; }}
  .summary-title {{ font-size:14px; font-weight:700; color:#1b3d6b; margin-bottom:12px; }}
  table {{ border-collapse:collapse; min-width:100%; }}
  th {{ background:#1b5aa7; color:#fff; padding:8px 10px; text-align:center; white-space:nowrap;
    font-size:12px; border:1px solid #1b5aa7; }}
  td {{ padding:7px 10px; border:1px solid #d7e2f0; white-space:nowrap; font-size:12px; }}
  .label-cell {{ background:#f0f5ff; font-weight:600; color:#1b3d6b; text-align:left; }}
  .val-cell {{ text-align:right; background:#f8fbff; }}
  .val-cell.highlight {{ font-weight:700; color:#1b5aa7; background:#ddeeff; }}
  .val-cell.cost {{ font-weight:700; color:#b85c00; background:#fffae8; }}
  #statusMsg {{ font-size:12px; color:#4e6178; margin-top:10px; }}
</style>
</head>
<body>
<div class="page">
  <h1>债务汇总分析表（{ANALYSIS_YEAR}年）</h1>
  <p class="desc">数据来源：各月计算表的合计行。与各月份页面共享同一份台账和事件数据。</p>

  <div class="month-nav">
    <div class="month-nav-title">月份页面跳转</div>
    <div class="month-links">{nav_html}</div>
  </div>

  <div class="summary-wrap">
    <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px;margin-bottom:10px;">
      <div class="summary-title" style="margin-bottom:0">全年各月汇总</div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;">
        <button onclick="copyTable('summaryTable')" style="{btn_style_copy}">&#128203; 复制表格</button>
        <button onclick="exportExcel('summaryTable','债务汇总分析表')" style="{btn_style_excel}">&#128196; 导出 Excel</button>
        <button onclick="exportCsv('summaryTable','债务汇总分析表')" style="{btn_style_csv}">&#128196; 导出 CSV</button>
      </div>
    </div>
    <table id="summaryTable"></table>
    <div id="statusMsg">加载中...</div>
  </div>
</div>

<script src="https://cdn.jsdelivr.net/npm/xlsx@0.18.5/dist/xlsx.full.min.js"></script>
<script>
  const ANALYSIS_YEAR = {ANALYSIS_YEAR};
  const ANALYSIS_START = "{ANALYSIS_START}";
  const MONTH_ENDS = {month_ends_json};
  const BASE_STORAGE_KEY = "{base_storage_key}";
  const EVENT_STORAGE_KEY = "{event_storage_key}";
  const LEGACY_EVENT_KEYS = {json.dumps(legacy_event_keys, ensure_ascii=False)};
  const DEFAULT_BASE_ORDERS = {default_base_orders_json};

  function emptyEvent() {{
    return {{ rate_change_date:"", new_rate:"", repayment_date:"", repayment_amount:"" }};
  }}

  function toDate(s) {{ return new Date(s + "T00:00:00"); }}
  function dateToStr(d) {{
    return d.getFullYear() + "-" +
      String(d.getMonth()+1).padStart(2,"0") + "-" +
      String(d.getDate()).padStart(2,"0");
  }}
  function addDays(dateStr, n) {{
    const d = toDate(dateStr); d.setDate(d.getDate()+n); return dateToStr(d);
  }}
  function daysInclusive(a, b) {{
    return Math.floor((toDate(b) - toDate(a)) / 86400000) + 1;
  }}
  function inRangeFor(dateStr, monthEnd) {{
    return dateStr >= ANALYSIS_START && dateStr <= monthEnd;
  }}

  function calcMonthSummary(monthEnd, baseOrders, orderEvents) {{
    let yearEndSum = 0, monthPrincipalSum = 0, weightedInterestSum = 0, weightedPrincipalSum = 0;

    baseOrders.forEach((order) => {{
      const e = orderEvents[order.order_id] || emptyEvent();
      const events = [];

      if (e.rate_change_date && e.new_rate !== "" && inRangeFor(e.rate_change_date, monthEnd))
        events.push({{ date: e.rate_change_date, priority: 0, type: "rate" }});
      if (e.repayment_date && e.repayment_amount !== "" && inRangeFor(e.repayment_date, monthEnd))
        events.push({{ date: e.repayment_date, priority: 1, type: "repayment" }});

      events.sort((a,b) => a.date === b.date ? a.priority - b.priority : (a.date < b.date ? -1 : 1));

      const principalStart = Number(order.principal_start);
      const repaymentAmount = e.repayment_amount === "" ? 0 : Number(e.repayment_amount);
      yearEndSum += principalStart;

      let segStart = ANALYSIS_START;
      let segPrincipal = principalStart;
      let segRate = Number(order.current_rate);

      const boundaries = [...events, {{ date: addDays(monthEnd, 1), priority:9, type:"end" }}];
      const orderRows = [];

      for (const boundary of boundaries) {{
        const segEnd = addDays(boundary.date, -1);
        if (segStart <= segEnd) {{
          const days = daysInclusive(segStart, segEnd);
          const wp = segPrincipal * days / 360;
          const wi = wp * segRate / 100;
          weightedInterestSum += wi;
          weightedPrincipalSum += wp;
          orderRows.push({{ principal: segPrincipal }});
        }}
        if (boundary.type === "rate") segRate = Number(e.new_rate);
        else if (boundary.type === "repayment") segPrincipal = Math.max(segPrincipal - repaymentAmount, 0);
        segStart = boundary.date;
      }}

      // 取该订单最后一行的本金作为月末余额
      if (orderRows.length > 0) monthPrincipalSum += orderRows[orderRows.length - 1].principal;
    }});

    const avgCost = weightedPrincipalSum > 0 ? (weightedInterestSum / weightedPrincipalSum * 100) : 0;
    return {{ yearEndSum, monthPrincipalSum, weightedInterestSum, avgCost }};
  }}

  function fmtNum(v) {{
    return Number(v).toLocaleString("zh-CN", {{ minimumFractionDigits:2, maximumFractionDigits:2 }});
  }}

  function render(baseOrders, orderEvents) {{
    const months = Array.from({{length:12}}, (_,i) => i+1);
    const summaries = months.map((m) => calcMonthSummary(MONTH_ENDS[m-1], baseOrders, orderEvents));

    const monthHeaders = months.map(m => `<th>${{m}}月</th>`).join("");
    const head = `<thead><tr><th style="min-width:120px">指标</th>${{monthHeaders}}</tr></thead>`;

    const row1tds = summaries.map(s => `<td class="val-cell">${{fmtNum(s.yearEndSum)}}</td>`).join("");
    const row2tds = summaries.map(s => `<td class="val-cell">${{fmtNum(s.weightedInterestSum)}}</td>`).join("");
    const row3tds = summaries.map(s => `<td class="val-cell cost">${{s.avgCost.toFixed(4)}}%</td>`).join("");

    // 第2行用highlight（月末余额/债务本金）
    const row1bds = summaries.map(s => `<td class="val-cell">${{fmtNum(s.yearEndSum)}}</td>`).join("");
    const row2bds = summaries.map(s => `<td class="val-cell highlight">${{fmtNum(s.monthPrincipalSum)}}</td>`).join("");

    const body = `<tbody>
      <tr><td class="label-cell">有息债务-月末余额</td>${{row2bds}}</tr>
      <tr><td class="label-cell">利息支出-累计（加权）</td>${{row2tds}}</tr>
      <tr><td class="label-cell">平均融资成本</td>${{row3tds}}</tr>
    </tbody>`;

    document.getElementById("summaryTable").innerHTML = head + body;
    document.getElementById("statusMsg").textContent =
      `数据已加载：${{baseOrders.length}} 个债务订单。`;
  }}

  // ---- 加载数据（与月份页面共享同套逻辑）----
  let baseOrders = [];
  let orderEvents = {{}};

  function loadBaseOrders() {{
    const raw = localStorage.getItem(BASE_STORAGE_KEY);
    if (raw) {{
      try {{
        const parsed = JSON.parse(raw);
        if (Array.isArray(parsed) && parsed.length > 0) {{ baseOrders = parsed; return; }}
      }} catch(_) {{}}
    }}
    baseOrders = [...DEFAULT_BASE_ORDERS];
  }}

  function loadEvents() {{
    let raw = localStorage.getItem(EVENT_STORAGE_KEY);
    if (!raw) {{
      const merged = {{}};
      let hasLegacy = false;
      LEGACY_EVENT_KEYS.forEach((key) => {{
        const lr = localStorage.getItem(key);
        if (!lr) return;
        try {{
          const p = JSON.parse(lr);
          Object.keys(p).forEach(id => {{ merged[id] = {{...( merged[id]||{{}}), ...p[id] }}; }});
          hasLegacy = true;
        }} catch(_) {{}}
      }});
      if (hasLegacy) {{ raw = JSON.stringify(merged); localStorage.setItem(EVENT_STORAGE_KEY, raw); }}
    }}
    if (raw) {{
      try {{ orderEvents = JSON.parse(raw) || {{}}; }} catch(_) {{ orderEvents = {{}}; }}
    }}
  }}

  loadBaseOrders();
  loadEvents();
  render(baseOrders, orderEvents);

  // 操作功能：复制、导出Excel、导出Csv
  function getTableData(tableId) {{
    const tbl = document.getElementById(tableId);
    const rows = Array.from(tbl.querySelectorAll("tr"));
    return rows.map(tr => Array.from(tr.querySelectorAll("th,td")).map(c => c.innerText.trim()));
  }}

  function copyTable(tableId) {{
    const data = getTableData(tableId);
    const text = data.map(r => r.join("\\t")).join("\\n");
    navigator.clipboard.writeText(text).then(() => {{
      document.getElementById("statusMsg").textContent = "表格内容已复制到剪贴板！";
    }});
  }}

  function exportCsv(tableId, filename) {{
    const data = getTableData(tableId);
    const csv = data.map(r => r.map(c => '"' + c.replace(/"/g, '""') + '"').join(",")).join("\\n");
    const bom = "\\uFEFF";
    const blob = new Blob([bom + csv], {{ type: "text/csv;charset=utf-8;" }});
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = filename + ".csv";
    a.click();
  }}

  function exportExcel(tableId, filename) {{
    const data = getTableData(tableId);
    const ws = XLSX.utils.aoa_to_sheet(data);
    const wb = XLSX.utils.book_new();
    XLSX.utils.book_append_sheet(wb, ws, "汇总");
    XLSX.writeFile(wb, filename + ".xlsx");
  }}
</script>
</body>
</html>
"""


def build_monthly_principal_interest_html() -> str:
    nav_html = build_month_nav("monthly-pi")
    base_storage_key = f"debtBaseOrdersV1_{ANALYSIS_YEAR}"
    event_storage_key = f"debtOrderEventsV3_{ANALYSIS_YEAR}"
    legacy_event_keys = [f"debtOrderEventsV2_{ANALYSIS_YEAR}_{m:02d}" for m in range(1, 13)]
    default_base_orders_json = json.dumps(DEFAULT_BASE_ORDERS, ensure_ascii=False)
    month_ends = [month_end_str(ANALYSIS_YEAR, m) for m in range(1, 13)]
    month_ends_json = json.dumps(month_ends, ensure_ascii=False)
    btn_style_copy = "cursor:pointer;padding:5px 12px;border-radius:6px;border:1px solid #c3d5ec;background:#f0f5ff;color:#1b3d6b;font-size:12px;"
    btn_style_excel = "cursor:pointer;padding:5px 12px;border-radius:6px;border:1px solid #1b7a1b;background:#eafaea;color:#1a4d1a;font-size:12px;"
    btn_style_csv = "cursor:pointer;padding:5px 12px;border-radius:6px;border:1px solid #b8860b;background:#fffae8;color:#7a5000;font-size:12px;"

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>债务分月本息表（{ANALYSIS_YEAR}年）</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: 'Microsoft YaHei', 'PingFang SC', sans-serif; background: #eef3fb; color: #1a2d44; font-size: 13px; }}
  .page {{ max-width: 1800px; margin: 0 auto; padding: 24px 12px 40px; }}
  h1 {{ font-size: 20px; font-weight: 700; color: #1b3d6b; margin-bottom: 6px; }}
  .desc {{ font-size: 12px; color: #4e6178; margin-bottom: 14px; }}
  .month-nav {{ overflow-x: auto; background:#fff; border:1px solid #d7e2f0; border-radius:12px;
    box-shadow:0 6px 18px rgba(9,38,74,0.08); padding:12px; margin-bottom:12px; }}
  .month-nav-title {{ font-size:12px; color:#4e6178; margin-bottom:8px; }}
  .month-links {{ display:flex; flex-wrap:wrap; gap:8px; }}
  .month-link {{ text-decoration:none; border:1px solid #c3d5ec; color:#2b4e74; background:#f5f9ff;
    border-radius:8px; padding:5px 10px; font-size:12px; }}
  .month-link.active {{ background:#1b5aa7; color:#fff; border-color:#1b5aa7; }}
  .month-link.summary-link {{ background:#fff7e6; border-color:#e6a800; color:#7a5000; }}
  .month-link.summary-link.active {{ background:#e6a800; color:#fff; border-color:#e6a800; }}
  .summary-wrap {{ overflow-x:auto; background:#fff; border:1px solid #d7e2f0; border-radius:12px;
    box-shadow:0 6px 18px rgba(9,38,74,0.08); padding:16px; }}
  .summary-title {{ font-size:14px; font-weight:700; color:#1b3d6b; margin-bottom:12px; }}
  table {{ border-collapse:collapse; min-width:100%; }}
  th {{ background:#1b5aa7; color:#fff; padding:8px 10px; text-align:center; white-space:nowrap;
    font-size:12px; border:1px solid #1b5aa7; }}
  td {{ padding:7px 10px; border:1px solid #d7e2f0; white-space:nowrap; font-size:12px; }}
  .label-cell {{ background:#f0f5ff; font-weight:600; color:#1b3d6b; text-align:left; position:sticky; left:0; z-index:1; }}
  .principal-cell {{ text-align:right; background:#ddeeff; color:#1b5aa7; font-weight:700; }}
  .interest-cell {{ text-align:right; background:#f8fbff; }}
  #statusMsg {{ font-size:12px; color:#4e6178; margin-top:10px; }}
</style>
</head>
<body>
<div class="page">
  <h1>债务分月-本息表（{ANALYSIS_YEAR}年）</h1>
  <p class="desc">行为编号，列按月份展开为“X月末余额债务本金”和“X月发生利息费用”。与各月份页面共享同一份台账和事件数据。</p>

  <div class="month-nav">
    <div class="month-nav-title">月份页面跳转</div>
    <div class="month-links">{nav_html}</div>
  </div>

  <div class="summary-wrap">
    <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px;margin-bottom:10px;">
      <div class="summary-title" style="margin-bottom:0">全年分月本息明细</div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;">
        <button onclick="copyTable('monthlyPrincipalInterestTable')" style="{btn_style_copy}">复制表格</button>
        <button onclick="exportExcel('monthlyPrincipalInterestTable','债务分月本息表')" style="{btn_style_excel}">导出 Excel</button>
        <button onclick="exportCsv('monthlyPrincipalInterestTable','债务分月本息表')" style="{btn_style_csv}">导出 CSV</button>
      </div>
    </div>
    <table id="monthlyPrincipalInterestTable"></table>
    <div id="statusMsg">加载中...</div>
  </div>
</div>

<script src="https://cdn.jsdelivr.net/npm/xlsx@0.18.5/dist/xlsx.full.min.js"></script>
<script>
  const ANALYSIS_YEAR = {ANALYSIS_YEAR};
  const ANALYSIS_START = "{ANALYSIS_START}";
  const MONTH_ENDS = {month_ends_json};
  const BASE_STORAGE_KEY = "{base_storage_key}";
  const EVENT_STORAGE_KEY = "{event_storage_key}";
  const LEGACY_EVENT_KEYS = {json.dumps(legacy_event_keys, ensure_ascii=False)};
  const DEFAULT_BASE_ORDERS = {default_base_orders_json};

  function emptyEvent() {{
    return {{ rate_change_date: "", new_rate: "", repayment_date: "", repayment_amount: "" }};
  }}

  function toDate(s) {{ return new Date(s + "T00:00:00"); }}
  function dateToStr(d) {{
    return d.getFullYear() + "-" +
      String(d.getMonth() + 1).padStart(2, "0") + "-" +
      String(d.getDate()).padStart(2, "0");
  }}
  function addDays(dateStr, n) {{
    const d = toDate(dateStr);
    d.setDate(d.getDate() + n);
    return dateToStr(d);
  }}
  function daysInclusive(a, b) {{
    return Math.floor((toDate(b) - toDate(a)) / 86400000) + 1;
  }}
  function inRangeFor(dateStr, monthEnd) {{
    return dateStr >= ANALYSIS_START && dateStr <= monthEnd;
  }}

  function calcOrderMonthDetail(order, eventConfig, monthEnd) {{
    const e = eventConfig || emptyEvent();
    const events = [];

    if (e.rate_change_date && e.new_rate !== "" && inRangeFor(e.rate_change_date, monthEnd)) {{
      events.push({{ date: e.rate_change_date, priority: 0, type: "rate" }});
    }}
    if (e.repayment_date && e.repayment_amount !== "" && inRangeFor(e.repayment_date, monthEnd)) {{
      events.push({{ date: e.repayment_date, priority: 1, type: "repayment" }});
    }}

    events.sort((a, b) => a.date === b.date ? a.priority - b.priority : (a.date < b.date ? -1 : 1));

    const repaymentAmount = e.repayment_amount === "" ? 0 : Number(e.repayment_amount);
    let segmentStart = ANALYSIS_START;
    let segmentPrincipal = Number(order.principal_start);
    let segmentRate = Number(order.current_rate);
    let monthInterest = 0;
    let monthEndPrincipal = Number(order.principal_start);

    const boundaries = [...events, {{ date: addDays(monthEnd, 1), priority: 9, type: "end" }}];

    for (const boundary of boundaries) {{
      const segmentEnd = addDays(boundary.date, -1);
      if (segmentStart <= segmentEnd) {{
        const days = daysInclusive(segmentStart, segmentEnd);
        const weightedPrincipal = segmentPrincipal * days / 360;
        const weightedInterest = weightedPrincipal * segmentRate / 100;
        monthInterest += weightedInterest;
        monthEndPrincipal = segmentPrincipal;
      }}

      if (boundary.type === "rate") {{
        segmentRate = Number(e.new_rate);
      }} else if (boundary.type === "repayment") {{
        segmentPrincipal = Math.max(segmentPrincipal - repaymentAmount, 0);
      }}

      segmentStart = boundary.date;
    }}

    return {{ monthEndPrincipal, monthInterest }};
  }}

  function fmtNum(v) {{
    return Number(v).toLocaleString("zh-CN", {{ minimumFractionDigits: 2, maximumFractionDigits: 2 }});
  }}

  function render(baseOrders, orderEvents) {{
    const monthHeaders = Array.from({{ length: 12 }}, (_, i) => i + 1)
      .map((m) => `<th>${{m}}月末余额债务本金</th><th>${{m}}月发生利息费用</th>`)
      .join("");
    const head = `<thead><tr><th style="min-width:120px">编号</th>${{monthHeaders}}</tr></thead>`;

    const body = baseOrders.map((order) => {{
      const tds = MONTH_ENDS.map((monthEnd) => {{
        const detail = calcOrderMonthDetail(order, orderEvents[order.order_id], monthEnd);
        return `
          <td class="principal-cell">${{fmtNum(detail.monthEndPrincipal)}}</td>
          <td class="interest-cell">${{fmtNum(detail.monthInterest)}}</td>`;
      }}).join("");
      return `<tr><td class="label-cell">${{order.order_id}}</td>${{tds}}</tr>`;
    }}).join("");

    document.getElementById("monthlyPrincipalInterestTable").innerHTML = head + `<tbody>${{body}}</tbody>`;
    document.getElementById("statusMsg").textContent = `数据已加载：${{baseOrders.length}} 个债务订单。`;
  }}

  let baseOrders = [];
  let orderEvents = {{}};

  function loadBaseOrders() {{
    const raw = localStorage.getItem(BASE_STORAGE_KEY);
    if (raw) {{
      try {{
        const parsed = JSON.parse(raw);
        if (Array.isArray(parsed) && parsed.length > 0) {{
          baseOrders = parsed;
          return;
        }}
      }} catch (_) {{}}
    }}
    baseOrders = [...DEFAULT_BASE_ORDERS];
  }}

  function loadEvents() {{
    let raw = localStorage.getItem(EVENT_STORAGE_KEY);
    if (!raw) {{
      const merged = {{}};
      let hasLegacy = false;
      LEGACY_EVENT_KEYS.forEach((key) => {{
        const legacyRaw = localStorage.getItem(key);
        if (!legacyRaw) return;
        try {{
          const parsed = JSON.parse(legacyRaw);
          Object.keys(parsed).forEach((orderId) => {{
            merged[orderId] = {{ ...(merged[orderId] || {{}}), ...parsed[orderId] }};
          }});
          hasLegacy = true;
        }} catch (_) {{}}
      }});
      if (hasLegacy) {{
        raw = JSON.stringify(merged);
        localStorage.setItem(EVENT_STORAGE_KEY, raw);
      }}
    }}
    if (raw) {{
      try {{
        orderEvents = JSON.parse(raw) || {{}};
      }} catch (_) {{
        orderEvents = {{}};
      }}
    }}
  }}

  function getTableData(tableId) {{
    const tbl = document.getElementById(tableId);
    const rows = Array.from(tbl.querySelectorAll("tr"));
    return rows.map((tr) => Array.from(tr.querySelectorAll("th,td")).map((c) => c.innerText.trim()));
  }}

  function copyTable(tableId) {{
    const data = getTableData(tableId);
    const text = data.map((r) => r.join("\\t")).join("\\n");
    navigator.clipboard.writeText(text).then(() => {{
      document.getElementById("statusMsg").textContent = "表格内容已复制到剪贴板！";
    }});
  }}

  function exportCsv(tableId, filename) {{
    const data = getTableData(tableId);
    const csv = data.map((r) => r.map((c) => '"' + c.replace(/"/g, '""') + '"').join(",")).join("\\n");
    const bom = "\\uFEFF";
    const blob = new Blob([bom + csv], {{ type: "text/csv;charset=utf-8;" }});
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = filename + ".csv";
    a.click();
  }}

  function exportExcel(tableId, filename) {{
    const data = getTableData(tableId);
    const ws = XLSX.utils.aoa_to_sheet(data);
    const wb = XLSX.utils.book_new();
    XLSX.utils.book_append_sheet(wb, ws, "分月本息");
    XLSX.writeFile(wb, filename + ".xlsx");
  }}

  loadBaseOrders();
  loadEvents();
  render(baseOrders, orderEvents);
</script>
</body>
</html>
"""


def build_html(month: int) -> str:
    month_end = month_end_str(ANALYSIS_YEAR, month)
    month_label = f"{month}月"
    columns = build_columns(month)
    nav_html = build_month_nav(f"month-{month:02d}")

    columns_json = json.dumps(columns, ensure_ascii=False)
    default_base_orders_json = json.dumps(DEFAULT_BASE_ORDERS, ensure_ascii=False)
    base_storage_key = f"debtBaseOrdersV1_{ANALYSIS_YEAR}"
    event_storage_key = f"debtOrderEventsV3_{ANALYSIS_YEAR}"
    legacy_event_keys = [f"debtOrderEventsV2_{ANALYSIS_YEAR}_{m:02d}" for m in range(1, 13)]
    btn_style_copy  = "cursor:pointer;padding:5px 12px;border-radius:6px;border:1px solid #c3d5ec;background:#f0f5ff;color:#1b3d6b;font-size:12px;"
    btn_style_excel = "cursor:pointer;padding:5px 12px;border-radius:6px;border:1px solid #1b7a1b;background:#eafaea;color:#1a4d1a;font-size:12px;"
    btn_style_csv   = "cursor:pointer;padding:5px 12px;border-radius:6px;border:1px solid #b8860b;background:#fffae8;color:#7a5000;font-size:12px;"

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>债务数据框（{month_label}）</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: "Microsoft YaHei", "PingFang SC", sans-serif;
    background: linear-gradient(180deg, #e7eef7 0%, #f5f8fd 100%);
    color: #1f2b3a;
    padding: 20px 14px 28px;
  }}
  .page {{
    max-width: 1600px;
    margin: 0 auto;
  }}
  h1 {{
    text-align: center;
    color: #173f73;
    letter-spacing: 1px;
    margin-bottom: 14px;
    font-size: 22px;
  }}
  .desc {{
    text-align: center;
    font-size: 12px;
    color: #4e6178;
    margin-bottom: 12px;
  }}
  .panel, .base-wrap, .table-wrap, .month-nav, .upload-wrap {{
    overflow-x: auto;
    background: #fff;
    border: 1px solid #d7e2f0;
    border-radius: 12px;
    box-shadow: 0 6px 18px rgba(9, 38, 74, 0.08);
    padding: 12px;
    margin-bottom: 12px;
  }}
  .upload-title {{
    font-size: 13px;
    color: #355273;
    margin-bottom: 8px;
    font-weight: 600;
  }}
  .base-title {{
    font-size: 13px;
    color: #355273;
    font-weight: 600;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 6px;
    user-select: none;
    margin-bottom: 0;
  }}
  .base-title .toggle-arrow {{
    display: inline-block;
    font-size: 10px;
    transition: transform 0.2s;
    color: #7a9cbf;
  }}
  .base-title.open .toggle-arrow {{
    transform: rotate(90deg);
  }}
  .base-table-body {{
    overflow: hidden;
    max-height: 0;
    transition: max-height 0.25s ease, margin-top 0.2s;
    margin-top: 0;
  }}
  .base-table-body.open {{
    max-height: 2000px;
    margin-top: 8px;
  }}
  .upload-desc {{
    font-size: 12px;
    color: #4e6178;
    line-height: 1.5;
    margin-bottom: 8px;
  }}
  .format-box {{
    border: 1px dashed #bfd0e7;
    border-radius: 8px;
    background: #f8fbff;
    padding: 8px;
    margin-bottom: 10px;
  }}
  .format-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 12px;
  }}
  .format-table th,
  .format-table td {{
    border: 1px solid #d7e2f0;
    padding: 5px 8px;
    text-align: left;
    white-space: nowrap;
  }}
  .drop-zone {{
    border: 2px dashed #8fb1dc;
    border-radius: 10px;
    background: #f3f8ff;
    padding: 16px;
    text-align: center;
    color: #2c4a6f;
    transition: background .15s ease, border-color .15s ease;
    cursor: pointer;
  }}
  .drop-zone.active {{
    background: #e6f1ff;
    border-color: #2e6eb6;
  }}
  .drop-main {{
    font-size: 13px;
    margin-bottom: 8px;
  }}
  .drop-sub {{
    font-size: 12px;
    color: #5a6f89;
    margin-bottom: 10px;
  }}
  .upload-status {{
    margin-top: 8px;
    min-height: 18px;
    font-size: 12px;
    color: #1f5f2f;
  }}
  .upload-status.error {{
    color: #a33535;
  }}
  .controls {{
    display: grid;
    grid-template-columns: repeat(5, minmax(130px, 1fr));
    gap: 10px;
    align-items: end;
  }}
  .field {{
    display: flex;
    flex-direction: column;
    gap: 6px;
  }}
  .field label {{
    font-size: 12px;
    color: #3e5268;
  }}
  .field input,
  .field select {{
    height: 34px;
    border-radius: 8px;
    border: 1px solid #bfd0e7;
    padding: 0 10px;
    font-size: 13px;
    color: #203246;
    background: #fbfdff;
  }}
  .actions {{
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }}
  .btn {{
    border: none;
    border-radius: 8px;
    height: 34px;
    padding: 0 14px;
    font-size: 13px;
    cursor: pointer;
    transition: transform .08s ease, filter .12s ease;
  }}
  .btn:hover {{
    filter: brightness(0.95);
  }}
  .btn:active {{
    transform: translateY(1px);
  }}
  .btn-primary {{
    background: #1b5aa7;
    color: #fff;
  }}
  .btn-ghost {{
    background: #edf3fb;
    color: #23456b;
  }}
  .hint {{
    margin-top: 10px;
    font-size: 12px;
    color: #4e6178;
    line-height: 1.45;
  }}
  .status {{
    margin-top: 8px;
    min-height: 18px;
    font-size: 12px;
    color: #1f5f2f;
  }}
  .status.error {{
    color: #a33535;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    white-space: nowrap;
    font-size: 13px;
  }}
  th, td {{
    border: 1px solid #ccd9ea;
    padding: 7px 10px;
  }}
  th {{
    text-align: center;
    color: #fff;
    background: #1b4f8f;
    font-weight: 600;
    line-height: 1.35;
  }}
  td {{
    text-align: right;
  }}
  td.center {{
    text-align: center;
  }}
  tr:hover td {{
    filter: brightness(0.96);
  }}
  .month-nav-title {{
    font-size: 12px;
    color: #4e6178;
    margin-bottom: 8px;
  }}
  .month-links {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
  }}
  .month-link {{
    text-decoration: none;
    border: 1px solid #c3d5ec;
    color: #2b4e74;
    background: #f5f9ff;
    border-radius: 8px;
    padding: 5px 10px;
    font-size: 12px;
  }}
  .month-link.active {{
    background: #1b5aa7;
    color: #fff;
    border-color: #1b5aa7;
  }}
  @media (max-width: 1100px) {{
    .controls {{
      grid-template-columns: repeat(2, minmax(130px, 1fr));
    }}
  }}
  @media (max-width: 680px) {{
    .controls {{
      grid-template-columns: 1fr;
    }}
  }}
</style>
</head>
<body>
<div class="page">
  <h1>债务明细数据框（{month_label}）</h1>
  <p class="desc">上传你的 Excel 后会替换演示台账；事件录入按订单生效，并在本页自动重算。</p>

  <div class="month-nav" style="margin-bottom:12px;">
    <div class="month-nav-title">月份页面跳转</div>
    <div class="month-links">{nav_html}</div>
  </div>

  <div class="upload-wrap">
    <div class="upload-title">Excel 上传（替换演示原始数据）</div>
    <div class="upload-desc">
      示例格式：请在第1个工作表中提供以下列名（必须一致）：
      <br>编号、债权人、债务起始日、债务到期日、当前利率（%）、25年末债务余额。
      <br>日期建议格式：YYYY-MM-DD（如 2024-01-15）。
    </div>

    <div class="format-box">
      <table class="format-table">
        <thead>
          <tr>
            <th>编号</th>
            <th>债权人</th>
            <th>债务起始日</th>
            <th>债务到期日</th>
            <th>当前利率（%）</th>
            <th>25年末债务余额</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>ORD-2026-001</td>
            <td>中国银行</td>
            <td>2024-01-15</td>
            <td>2027-01-15</td>
            <td>4.35</td>
            <td>1000000</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div id="dropZone" class="drop-zone">
      <div class="drop-main">拖动 Excel 文件到这里，或点击选择文件</div>
      <div class="drop-sub">支持 .xlsx / .xls（仅读取第1个工作表）</div>
      <button id="chooseFileBtn" class="btn btn-primary" type="button">选择 Excel 文件</button>
      <input id="excelFileInput" type="file" accept=".xlsx,.xls" style="display:none;">
    </div>
    <div id="uploadStatus" class="upload-status">当前使用：演示数据（未上传）。</div>
  </div>

  <div class="base-wrap">
    <div class="base-title" id="baseTitleToggle" onclick="toggleBaseTable()">
      <span class="toggle-arrow">&#9654;</span>
      当前原始数据（每个订单仅1行，点击展开/收起）
    </div>
    <div class="base-table-body" id="baseTableBody">
      <table id="baseTable"></table>
    </div>
  </div>

  <div class="panel">
    <div class="controls">
      <div class="field">
        <label for="orderId">编号</label>
        <select id="orderId"></select>
      </div>

      <div class="field">
        <label for="rateChangeDate">利率变化日期（{ANALYSIS_START} ~ {month_end}）</label>
        <input id="rateChangeDate" type="date" min="{ANALYSIS_START}" max="{month_end}">
      </div>

      <div class="field">
        <label for="newRate">变动后利率（%）</label>
        <input id="newRate" type="number" step="0.01" min="0" placeholder="例如 4.10">
      </div>

      <div class="field">
        <label for="repaymentDate">还款日期（{ANALYSIS_START} ~ {month_end}）</label>
        <input id="repaymentDate" type="date" min="{ANALYSIS_START}" max="{month_end}">
      </div>

      <div class="field">
        <label for="repaymentAmount">还款金额</label>
        <input id="repaymentAmount" type="number" step="0.01" min="0" placeholder="例如 150000">
      </div>
    </div>

    <div class="actions" style="margin-top:10px;">
      <button id="applyBtn" class="btn btn-primary">应用到该订单</button>
      <button id="clearBtn" class="btn btn-ghost">清空该订单事件</button>
    </div>

    <div class="hint">
      规则：1) 第一行计息起始日固定 {ANALYSIS_START}；2) 最后一行计息结束日固定 {month_end}；
      3) 加权本金 = 本金 × 占用天数 / 360；4) 加权利息 = 加权本金 × 计息利率 / 100。
    </div>
    <div id="status" class="status"></div>
  </div>

  <div class="table-wrap">
    <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:8px;">
      <button onclick="copyTable('debtTable')" style="{btn_style_copy}">&#128203; 复制表格</button>
      <button onclick="exportExcel('debtTable','债务明细_{month_label}')" style="{btn_style_excel}">&#128196; 导出 Excel</button>
      <button onclick="exportCsv('debtTable','债务明细_{month_label}')" style="{btn_style_csv}">&#128196; 导出 CSV</button>
    </div>
    <table id="debtTable"></table>
  </div>


</div>

<script src="https://cdn.jsdelivr.net/npm/xlsx@0.18.5/dist/xlsx.full.min.js"></script>
<script>
  const COLUMNS = {columns_json};
  const DEFAULT_BASE_ORDERS = {default_base_orders_json};

  const ANALYSIS_START = "{ANALYSIS_START}";
  const MONTH_END = "{month_end}";
  const BASE_STORAGE_KEY = "{base_storage_key}";
  const EVENT_STORAGE_KEY = "{event_storage_key}";
  const LEGACY_EVENT_KEYS = {json.dumps(legacy_event_keys, ensure_ascii=False)};
  const MONTH_PRINCIPAL_COL = COLUMNS[10];

  let baseOrders = [];
  let orderEvents = {{}};

  const dropZone = document.getElementById("dropZone");
  const chooseFileBtn = document.getElementById("chooseFileBtn");
  const excelFileInput = document.getElementById("excelFileInput");
  const uploadStatusEl = document.getElementById("uploadStatus");

  const orderSelect = document.getElementById("orderId");
  const rateChangeDateInput = document.getElementById("rateChangeDate");
  const newRateInput = document.getElementById("newRate");
  const repaymentDateInput = document.getElementById("repaymentDate");
  const repaymentAmountInput = document.getElementById("repaymentAmount");
  const applyBtn = document.getElementById("applyBtn");
  const clearBtn = document.getElementById("clearBtn");
  const statusEl = document.getElementById("status");
  const baseTable = document.getElementById("baseTable");
  const debtTable = document.getElementById("debtTable");

  function emptyEvent() {{
    return {{
      rate_change_date: "",
      new_rate: "",
      repayment_date: "",
      repayment_amount: "",
    }};
  }}

  function setUploadStatus(msg, isError = false) {{
    uploadStatusEl.textContent = msg;
    uploadStatusEl.className = isError ? "upload-status error" : "upload-status";
  }}

  function setStatus(msg, isError = false) {{
    statusEl.textContent = msg;
    statusEl.className = isError ? "status error" : "status";
  }}

  function toDate(s) {{
    return new Date(s + "T00:00:00");
  }}

  function dateToStr(d) {{
    const y = d.getFullYear();
    const m = String(d.getMonth() + 1).padStart(2, "0");
    const day = String(d.getDate()).padStart(2, "0");
    return `${{y}}-${{m}}-${{day}}`;
  }}

  function addDays(dateStr, n) {{
    const d = toDate(dateStr);
    d.setDate(d.getDate() + n);
    return dateToStr(d);
  }}

  function daysInclusive(startStr, endStr) {{
    const start = toDate(startStr);
    const end = toDate(endStr);
    return Math.floor((end - start) / 86400000) + 1;
  }}

  function inRange(dateStr) {{
    return dateStr >= ANALYSIS_START && dateStr <= MONTH_END;
  }}

  function fmt(col, value) {{
    if (value === "" || value === null || value === undefined) return "";
    if (col === "占用天数") return String(Math.round(Number(value)));
    if (["当前利率（%）", "变动后利率（%）", "计息利率"].includes(col)) {{
      return Number(value).toFixed(2);
    }}
    if (["还款金额", "25年末债务余额", MONTH_PRINCIPAL_COL, "加权利息", "加权本金"].includes(col)) {{
      return Number(value).toLocaleString("zh-CN", {{ minimumFractionDigits: 2, maximumFractionDigits: 2 }});
    }}
    return String(value);
  }}

  function normalizeDateValue(v) {{
    if (v === null || v === undefined || v === "") return "";

    if (typeof v === "number" && window.XLSX && XLSX.SSF) {{
      const parsed = XLSX.SSF.parse_date_code(v);
      if (parsed) {{
        const y = parsed.y;
        const m = String(parsed.m).padStart(2, "0");
        const d = String(parsed.d).padStart(2, "0");
        return `${{y}}-${{m}}-${{d}}`;
      }}
    }}

    const text = String(v).trim().replace(/[./]/g, "-");
    const m = text.match(/^(\\d{{4}})-(\\d{{1,2}})-(\\d{{1,2}})$/);
    if (m) {{
      const y = m[1];
      const mm = String(Number(m[2])).padStart(2, "0");
      const dd = String(Number(m[3])).padStart(2, "0");
      return `${{y}}-${{mm}}-${{dd}}`;
    }}

    return "";
  }}

  function saveBaseOrders() {{
    localStorage.setItem(BASE_STORAGE_KEY, JSON.stringify(baseOrders));
  }}

  function loadBaseOrders() {{
    const raw = localStorage.getItem(BASE_STORAGE_KEY);
    if (!raw) {{
      baseOrders = [...DEFAULT_BASE_ORDERS];
      setUploadStatus("当前使用：演示数据（未上传）。");
      return;
    }}

    try {{
      const parsed = JSON.parse(raw);
      if (!Array.isArray(parsed) || parsed.length === 0) throw new Error("invalid");
      baseOrders = parsed;
      setUploadStatus(`当前使用：已上传数据（${{baseOrders.length}} 个订单）。`);
    }} catch (_e) {{
      baseOrders = [...DEFAULT_BASE_ORDERS];
      setUploadStatus("已发现损坏的上传数据，已回退到演示数据。", true);
    }}
  }}

  function saveEvents() {{
    localStorage.setItem(EVENT_STORAGE_KEY, JSON.stringify(orderEvents));
  }}

  function syncOrderEvents() {{
    const next = {{}};
    baseOrders.forEach((o) => {{
      next[o.order_id] = orderEvents[o.order_id] || emptyEvent();
    }});
    orderEvents = next;
  }}

  function loadEvents() {{
    let raw = localStorage.getItem(EVENT_STORAGE_KEY);

    if (!raw) {{
      const merged = {{}};
      let hasLegacy = false;
      LEGACY_EVENT_KEYS.forEach((key) => {{
        const legacyRaw = localStorage.getItem(key);
        if (!legacyRaw) return;
        try {{
          const parsed = JSON.parse(legacyRaw);
          Object.keys(parsed).forEach((orderId) => {{
            merged[orderId] = {{ ...(merged[orderId] || {{}}), ...parsed[orderId] }};
          }});
          hasLegacy = true;
        }} catch (_e) {{
          // ignore broken legacy data
        }}
      }});

      if (hasLegacy) {{
        raw = JSON.stringify(merged);
        localStorage.setItem(EVENT_STORAGE_KEY, raw);
      }}
    }}

    if (!raw) {{
      orderEvents = {{}};
      syncOrderEvents();
      return;
    }}

    try {{
      const parsed = JSON.parse(raw);
      orderEvents = parsed || {{}};
    }} catch (_e) {{
      orderEvents = {{}};
    }}

    syncOrderEvents();
  }}

  function renderBaseTable() {{
    const baseCols = ["编号", "债权人", "债务起始日", "债务到期日", "当前利率（%）", "25年末债务余额"];
    const head = `<thead><tr>${{baseCols.map((c) => `<th>${{c}}</th>`).join("")}}</tr></thead>`;
    const body = baseOrders
      .map((o, idx) => {{
        const bg = idx % 2 === 0 ? "#f6f9ff" : "#fcfdff";
        const principal = Number(o.principal_start).toLocaleString("zh-CN", {{ minimumFractionDigits: 2, maximumFractionDigits: 2 }});
        return `<tr>
          <td class="center" style="background:${{bg}}">${{o.order_id}}</td>
          <td class="center" style="background:${{bg}}">${{o.creditor}}</td>
          <td class="center" style="background:${{bg}}">${{o.debt_start}}</td>
          <td class="center" style="background:${{bg}}">${{o.debt_due}}</td>
          <td style="background:${{bg}}">${{Number(o.current_rate).toFixed(2)}}</td>
          <td style="background:${{bg}}">${{principal}}</td>
        </tr>`;
      }})
      .join("");

    baseTable.innerHTML = head + `<tbody>${{body}}</tbody>`;
  }}

  function loadInputs(orderId) {{
    const e = orderEvents[orderId] || emptyEvent();
    rateChangeDateInput.value = e.rate_change_date || "";
    newRateInput.value = e.new_rate || "";
    repaymentDateInput.value = e.repayment_date || "";
    repaymentAmountInput.value = e.repayment_amount || "";
  }}

  function generateRows(order, eventConfig) {{
    const e = eventConfig || emptyEvent();
    const events = [];

    if (e.rate_change_date && e.new_rate !== "") {{
      if (inRange(e.rate_change_date)) {{
        events.push({{ date: e.rate_change_date, priority: 0, type: "rate" }});
      }}
    }}

    if (e.repayment_date && e.repayment_amount !== "") {{
      if (inRange(e.repayment_date)) {{
        events.push({{ date: e.repayment_date, priority: 1, type: "repayment" }});
      }}
    }}

    events.sort((a, b) => {{
      if (a.date === b.date) return a.priority - b.priority;
      return a.date < b.date ? -1 : 1;
    }});

    const principalStart = Number(order.principal_start);
    const repaymentAmount = e.repayment_amount === "" ? 0 : Number(e.repayment_amount);
    const yearEndBalance = principalStart;

    let segmentStart = ANALYSIS_START;
    let segmentPrincipal = principalStart;
    let segmentRate = Number(order.current_rate);

    let pendingLabel = emptyEvent();

    const boundaries = [...events, {{ date: addDays(MONTH_END, 1), priority: 9, type: "end" }}];
    const rows = [];

    for (const boundary of boundaries) {{
      const segmentEnd = addDays(boundary.date, -1);

      if (segmentStart <= segmentEnd) {{
        const days = daysInclusive(segmentStart, segmentEnd);
        const weightedPrincipal = segmentPrincipal * days / 360;
        const weightedInterest = weightedPrincipal * segmentRate / 100;

        rows.push({{
          "编号": order.order_id,
          "债权人": order.creditor,
          "债务起始日": order.debt_start,
          "债务到期日": order.debt_due,
          "当前利率（%）": Number(order.current_rate),
          "利率变化的日期": pendingLabel.rate_change_date,
          "变动后利率（%）": pendingLabel.new_rate,
          "还款日期": pendingLabel.repayment_date,
          "还款金额": pendingLabel.repayment_amount,
          "25年末债务余额": yearEndBalance,
          [MONTH_PRINCIPAL_COL]: segmentPrincipal,
          "计息起始日": segmentStart,
          "计息结束日": segmentEnd,
          "占用天数": days,
          "计息利率": segmentRate,
          "加权利息": weightedInterest,
          "加权本金": weightedPrincipal,
        }});

        pendingLabel = emptyEvent();
      }}

      if (boundary.type === "rate") {{
        segmentRate = Number(e.new_rate);
        pendingLabel.rate_change_date = boundary.date;
        pendingLabel.new_rate = Number(e.new_rate);
      }} else if (boundary.type === "repayment") {{
        segmentPrincipal = Math.max(segmentPrincipal - repaymentAmount, 0);
        pendingLabel.repayment_date = boundary.date;
        pendingLabel.repayment_amount = repaymentAmount;
      }}

      segmentStart = boundary.date;
    }}

    for (let i = 1; i < rows.length; i += 1) {{
      rows[i]["编号"] = "";
      rows[i]["债权人"] = "";
      rows[i]["债务起始日"] = "";
      rows[i]["债务到期日"] = "";
      rows[i]["当前利率（%）"] = "";
      rows[i]["25年末债务余额"] = "";
    }}

    return rows;
  }}

  function renderTable() {{
    const allRows = [];

    baseOrders.forEach((order, orderIndex) => {{
      const rows = generateRows(order, orderEvents[order.order_id]);
      rows.forEach((row, ri) => allRows.push({{ ...row, __groupIndex: orderIndex, __isLastInGroup: ri === rows.length - 1 }}));
    }});

    const head = `<thead><tr>${{COLUMNS.map((c) => `<th>${{c.replace("\\n", "<br>")}}</th>`).join("")}}</tr></thead>`;

    const bodyRows = allRows
      .map((row) => {{
        const bg = row.__groupIndex % 2 === 0 ? "#f2f7ff" : "#fbfdff";
        const tds = COLUMNS
          .map((col, idx) => {{
            const val = fmt(col, row[col]);
            const centerCols = [0, 1, 2, 3, 5, 7, 11, 12];
            let cls = centerCols.includes(idx) ? "center" : "";
            let extraStyle = "";
            if (row.__isLastInGroup && col === MONTH_PRINCIPAL_COL) {{
              extraStyle = "font-weight:700;color:#1b5aa7;background:#ddeeff !important;border-bottom:2px solid #1b5aa7;";
            }}
            return `<td class="${{cls}}" style="background:${{bg}};${{extraStyle}}">${{val}}</td>`;
          }})
          .join("");
        return `<tr>${{tds}}</tr>`;
      }})
      .join("");

    // ---- 合计行 ----
    // 25年末债务余额：汇总整个列（后续行为空值自动跳过）
    const yearEndSum = allRows
      .reduce((s, r) => s + (Number(r["25年末债务余额"]) || 0), 0);
    // X月末余额债务本金：同上，取每个订单最后一行
    const monthPrincipalSum = allRows
      .filter(r => r.__isLastInGroup)
      .reduce((s, r) => s + (Number(r[MONTH_PRINCIPAL_COL]) || 0), 0);
    // 加权利息、加权本金：所有行累加
    const weightedInterestSum = allRows.reduce((s, r) => s + (Number(r["加权利息"]) || 0), 0);
    const weightedPrincipalSum = allRows.reduce((s, r) => s + (Number(r["加权本金"]) || 0), 0);

    const sumCols = new Set(["25年末债务余额", MONTH_PRINCIPAL_COL, "加权利息", "加权本金"]);
    const sumValues = {{
      "25年末债务余额": yearEndSum,
      [MONTH_PRINCIPAL_COL]: monthPrincipalSum,
      "加权利息": weightedInterestSum,
      "加权本金": weightedPrincipalSum,
    }};

    const sumTds = COLUMNS.map((col, idx) => {{
      const centerCols = [0, 1, 2, 3, 5, 7, 11, 12];
      const align = centerCols.includes(idx) ? "center" : "right";
      if (idx === 0) {{
        return `<td style="text-align:center;font-weight:700;color:#fff;background:#1b5aa7;">合计</td>`;
      }}
      if (sumCols.has(col)) {{
        const isMonthPrincipal = col === MONTH_PRINCIPAL_COL;
        const style = isMonthPrincipal
          ? "font-weight:700;color:#1b5aa7;background:#ddeeff;border-top:2px solid #1b5aa7;border-bottom:3px double #1b5aa7;text-align:right;"
          : "font-weight:700;color:#1b5aa7;background:#e8f0fb;border-top:2px solid #1b5aa7;text-align:right;";
        return `<td style="${{style}}">${{fmt(col, sumValues[col])}}</td>`;
      }}
      return `<td style="background:#e8f0fb;border-top:2px solid #1b5aa7;text-align:${{align}};"></td>`;
    }}).join("");

    const sumRow = `<tr>${{sumTds}}</tr>`;

    // ---- 平均融资成本行 ----
    const avgCost = weightedPrincipalSum > 0 ? (weightedInterestSum / weightedPrincipalSum * 100) : 0;
    const avgCostTds = COLUMNS.map((col, idx) => {{
      const centerCols = [0, 1, 2, 3, 5, 7, 11, 12];
      const align = centerCols.includes(idx) ? "center" : "right";
      const baseStyle = `background:#fffae8;border-top:2px solid #e6a800;text-align:${{align}};`;
      if (idx === 0) {{
        return `<td style="text-align:center;font-weight:700;color:#fff;background:#e6a800;">平均融资成本</td>`;
      }}
      if (col === "计息利率") {{
        return `<td style="${{baseStyle}}font-weight:700;color:#b85c00;">${{avgCost.toFixed(4)}}%</td>`;
      }}
      return `<td style="${{baseStyle}}"></td>`;
    }}).join("");
    const avgRow = `<tr>${{avgCostTds}}</tr>`;

    debtTable.innerHTML = head + `<tbody>${{bodyRows}}${{sumRow}}${{avgRow}}</tbody>`;
  }}

  function validateInput(e) {{
    if (e.rate_change_date && !inRange(e.rate_change_date)) {{
      return `利率变化日期不在 ${{ANALYSIS_START}} ~ ${{MONTH_END}} 范围内。`;
    }}
    if (e.repayment_date && !inRange(e.repayment_date)) {{
      return `还款日期不在 ${{ANALYSIS_START}} ~ ${{MONTH_END}} 范围内。`;
    }}

    const hasRateDate = !!e.rate_change_date;
    const hasNewRate = e.new_rate !== "";
    if (hasRateDate !== hasNewRate) {{
      return "利率变化日期和变动后利率需要同时填写或同时留空。";
    }}

    const hasRepDate = !!e.repayment_date;
    const hasRepAmount = e.repayment_amount !== "";
    if (hasRepDate !== hasRepAmount) {{
      return "还款日期和还款金额需要同时填写或同时留空。";
    }}

    if (hasNewRate && Number(e.new_rate) < 0) {{
      return "变动后利率不能小于 0。";
    }}
    if (hasRepAmount && Number(e.repayment_amount) < 0) {{
      return "还款金额不能小于 0。";
    }}

    return "";
  }}

  function initOrderSelect() {{
    orderSelect.innerHTML = baseOrders
      .map((o) => `<option value="${{o.order_id}}">${{o.order_id}}</option>`)
      .join("");

    if (!orderSelect.value && baseOrders.length > 0) {{
      orderSelect.value = baseOrders[0].order_id;
    }}
    if (orderSelect.value) loadInputs(orderSelect.value);
  }}

  function normalizeUploadedRows(rows) {{
    const required = ["编号", "债权人", "债务起始日", "债务到期日", "当前利率（%）", "25年末债务余额"];
    if (!rows.length) return {{ error: "Excel 第一张表没有数据行。" }};

    for (const col of required) {{
      if (!(col in rows[0])) {{
        return {{ error: `缺少必填列：${{col}}` }};
      }}
    }}

    const normalized = [];
    const seen = new Set();

    for (let i = 0; i < rows.length; i += 1) {{
      const r = rows[i];
      const orderId = String(r["编号"] || "").trim();
      const creditor = String(r["债权人"] || "").trim();
      const debtStart = normalizeDateValue(r["债务起始日"]);
      const debtDue = normalizeDateValue(r["债务到期日"]);
      const currentRate = Number(r["当前利率（%）"]);
      const principalStart = Number(r["25年末债务余额"]);

      if (!orderId) return {{ error: `第 ${{i + 2}} 行：编号为空。` }};
      if (!creditor) return {{ error: `第 ${{i + 2}} 行：债权人为空。` }};
      if (!debtStart) return {{ error: `第 ${{i + 2}} 行：债务起始日格式无效。` }};
      if (!debtDue) return {{ error: `第 ${{i + 2}} 行：债务到期日格式无效。` }};
      if (!Number.isFinite(currentRate)) return {{ error: `第 ${{i + 2}} 行：当前利率（%）不是数字。` }};
      if (!Number.isFinite(principalStart)) return {{ error: `第 ${{i + 2}} 行：25年末债务余额不是数字。` }};
      if (seen.has(orderId)) return {{ error: `第 ${{i + 2}} 行：编号重复（${{orderId}}）。` }};

      seen.add(orderId);
      normalized.push({{
        order_id: orderId,
        creditor,
        debt_start: debtStart,
        debt_due: debtDue,
        current_rate: currentRate,
        principal_start: principalStart,
      }});
    }}

    return {{ data: normalized }};
  }}

  function applyUploadedBaseOrders(newOrders) {{
    baseOrders = newOrders;
    syncOrderEvents();
    saveBaseOrders();
    saveEvents();

    renderBaseTable();
    initOrderSelect();
    renderTable();

    setUploadStatus(`上传成功：已替换为 ${{newOrders.length}} 个订单。`);
    setStatus("已按上传台账完成重算。你可继续录入事件。");
  }}

  function handleExcelFile(file) {{
    const lower = file.name.toLowerCase();
    if (!(lower.endsWith(".xlsx") || lower.endsWith(".xls"))) {{
      setUploadStatus("仅支持 .xlsx 或 .xls 文件。", true);
      return;
    }}

    if (!window.XLSX) {{
      setUploadStatus("Excel 解析组件未加载，请检查网络后重试。", true);
      return;
    }}

    const reader = new FileReader();
    reader.onload = (evt) => {{
      try {{
        const bytes = new Uint8Array(evt.target.result);
        const wb = XLSX.read(bytes, {{ type: "array" }});
        const firstSheet = wb.Sheets[wb.SheetNames[0]];
        const rows = XLSX.utils.sheet_to_json(firstSheet, {{ defval: "" }});
        const parsed = normalizeUploadedRows(rows);
        if (parsed.error) {{
          setUploadStatus(`上传失败：${{parsed.error}}`, true);
          return;
        }}
        applyUploadedBaseOrders(parsed.data);
      }} catch (err) {{
        setUploadStatus(`上传失败：${{err.message || "文件解析异常"}}`, true);
      }}
    }};
    reader.readAsArrayBuffer(file);
  }}

  function bindUploadActions() {{
    chooseFileBtn.addEventListener("click", () => excelFileInput.click());
    dropZone.addEventListener("click", () => excelFileInput.click());

    excelFileInput.addEventListener("change", (e) => {{
      if (e.target.files && e.target.files[0]) handleExcelFile(e.target.files[0]);
      e.target.value = "";
    }});

    ["dragenter", "dragover"].forEach((evtName) => {{
      dropZone.addEventListener(evtName, (e) => {{
        e.preventDefault();
        e.stopPropagation();
        dropZone.classList.add("active");
      }});
    }});

    ["dragleave", "drop"].forEach((evtName) => {{
      dropZone.addEventListener(evtName, (e) => {{
        e.preventDefault();
        e.stopPropagation();
        dropZone.classList.remove("active");
      }});
    }});

    dropZone.addEventListener("drop", (e) => {{
      const files = e.dataTransfer && e.dataTransfer.files;
      if (files && files[0]) handleExcelFile(files[0]);
    }});
  }}

  orderSelect.addEventListener("change", () => {{
    loadInputs(orderSelect.value);
    setStatus("已切换订单，可修改该订单事件后点击“应用到该订单”。");
  }});

  applyBtn.addEventListener("click", () => {{
    const orderId = orderSelect.value;
    if (!orderId) {{
      setStatus("当前没有可用订单，请先上传有效台账或恢复演示数据。", true);
      return;
    }}

    const nextEvent = {{
      rate_change_date: rateChangeDateInput.value,
      new_rate: newRateInput.value === "" ? "" : Number(newRateInput.value),
      repayment_date: repaymentDateInput.value,
      repayment_amount: repaymentAmountInput.value === "" ? "" : Number(repaymentAmountInput.value),
    }};

    const err = validateInput(nextEvent);
    if (err) {{
      setStatus(err, true);
      return;
    }}

    orderEvents[orderId] = nextEvent;
    saveEvents();
    renderTable();
    setStatus(`已应用：${{orderId}} 的事件已更新并完成重算。`);
  }});

  clearBtn.addEventListener("click", () => {{
    const orderId = orderSelect.value;
    if (!orderId) return;
    orderEvents[orderId] = emptyEvent();
    saveEvents();
    loadInputs(orderId);
    renderTable();
    setStatus(`已清空：${{orderId}} 的事件已移除，恢复为基础1行计算。`);
  }});

  function toggleBaseTable() {{
    const title = document.getElementById("baseTitleToggle");
    const body  = document.getElementById("baseTableBody");
    const isOpen = body.classList.contains("open");
    if (isOpen) {{
      body.classList.remove("open");
      title.classList.remove("open");
    }} else {{
      body.classList.add("open");
      title.classList.add("open");
    }}
  }}

  loadBaseOrders();
  loadEvents();
  bindUploadActions();
  renderBaseTable();
  initOrderSelect();
  renderTable();
  setStatus("已加载数据：可上传 Excel 替换演示台账，或直接录入事件。可在顶部切换月份。");

  // 操作功能：复制、导出Excel、导出Csv
  function getTableData(tableId) {{
    const tbl = document.getElementById(tableId);
    const rows = Array.from(tbl.querySelectorAll("tr"));
    return rows.map(tr => Array.from(tr.querySelectorAll("th,td")).map(c => c.innerText.trim()));
  }}

  function copyTable(tableId) {{
    const data = getTableData(tableId);
    const text = data.map(r => r.join("\\t")).join("\\n");
    navigator.clipboard.writeText(text).then(() => {{
      setStatus("表格内容已复制到剪贴板！");
    }});
  }}

  function exportCsv(tableId, filename) {{
    const data = getTableData(tableId);
    const csv = data.map(r => r.map(c => '"' + c.replace(/"/g, '""') + '"').join(",")).join("\\n");
    const bom = "\\uFEFF";
    const blob = new Blob([bom + csv], {{ type: "text/csv;charset=utf-8;" }});
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = filename + ".csv";
    a.click();
  }}

  function exportExcel(tableId, filename) {{
    const data = getTableData(tableId);
    const ws = XLSX.utils.aoa_to_sheet(data);
    const wb = XLSX.utils.book_new();
    XLSX.utils.book_append_sheet(wb, ws, "{month_label}");
    XLSX.writeFile(wb, filename + ".xlsx");
  }}
</script>
</body>
</html>
"""


def main() -> None:
    html_by_month: dict[int, str] = {}
    OUTPUT_DIR.mkdir(exist_ok=True)

    for month in range(1, 13):
        html = build_html(month)
        file_name = f"债务数据框_{month:02d}月.html"
        with open(OUTPUT_DIR / file_name, "w", encoding="utf-8") as f:
            f.write(html)
        html_by_month[month] = html

    summary_html = build_summary_html()
    with open(OUTPUT_DIR / "债务数据框_汇总.html", "w", encoding="utf-8") as f:
        f.write(summary_html)

    monthly_principal_interest_html = build_monthly_principal_interest_html()
    with open(OUTPUT_DIR / "债务数据框_分月本息.html", "w", encoding="utf-8") as f:
        f.write(monthly_principal_interest_html)

    today = date.today()
    default_month = today.month if today.year == ANALYSIS_YEAR else 12
    default_month = max(1, min(12, default_month))

    with open(OUTPUT_DIR / ENTRY_FILE_NAME, "w", encoding="utf-8") as f:
        f.write(html_by_month[default_month])

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(build_index_html())

    print(f"HTML 文件已生成到目录：{OUTPUT_DIR}")
    print(f"默认入口文件：{OUTPUT_DIR / ENTRY_FILE_NAME}（当前指向 {default_month} 月页面）")
    print("GitHub Pages 入口文件：index.html")


if __name__ == "__main__":
    main()

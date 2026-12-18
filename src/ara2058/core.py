"""Core scoring for ARA 2058 — Climate Adaptation Futures Lab. Standard library only."""
FIELDS = [("risk_reduction", 100, 0.45, False),
          ("co_benefit", 100, 0.3, False),
          ("cost_m", 100, 0.25, True)]
ACCENT = "#c084fc"
DEMO_ITEMS = [{'name': 'Wetland buffer', 'risk_reduction': 86, 'co_benefit': 90, 'cost_m': 35}, {'name': 'Cool roofs', 'risk_reduction': 64, 'co_benefit': 55, 'cost_m': 20}, {'name': 'Flood gates', 'risk_reduction': 92, 'co_benefit': 30, 'cost_m': 85}, {'name': 'Drought crops', 'risk_reduction': 78, 'co_benefit': 70, 'cost_m': 15}, {'name': 'Shade corridors', 'risk_reduction': 58, 'co_benefit': 82, 'cost_m': 12}, {'name': 'Early warning', 'risk_reduction': 88, 'co_benefit': 45, 'cost_m': 8}]

def band(score):
    return "high" if score >= 75 else "moderate" if score >= 55 else "watch" if score >= 35 else "low"

def score_item(item):
    total = 0.0
    for key, cap, weight, invert in FIELDS:
        if key not in item:
            raise ValueError(f"missing field {key}")
        value = float(item[key])
        x = max(0.0, min(1.0, value / cap))
        if invert:
            x = 1.0 - x
        total += weight * x
    return round(total * 100 + 1e-9, 1)

def analyze(items):
    if not isinstance(items, list) or not items:
        raise ValueError("items must be a non-empty list")
    out = []
    for item in items:
        if not isinstance(item, dict) or not str(item.get("name", "")).strip():
            raise ValueError("each item needs a name")
        s = score_item(item)
        row = {"name": str(item["name"])}
        for key, _cap, _w, _inv in FIELDS:
            row[key] = float(item[key])
        row["score"] = s
        row["band"] = band(s)
        out.append(row)
    out.sort(key=lambda r: (-r["score"], r["name"]))
    average = round(sum(r["score"] for r in out) / len(out) + 1e-9, 1)
    return {"agente": "ara2058", "porta": 20580, "items": out,
            "average": average, "top": out[0]["name"], "count": len(out)}

def demo():
    return analyze([dict(i) for i in DEMO_ITEMS])

TITLES = {"en": 'ARA 2058 — Climate Adaptation Futures Lab', "pt": 'ARA 2058 — Laboratório de Futuros de Adaptação Climática', "es": 'ARA 2058 — Laboratorio de Futuros de Adaptación Climática'}

def report(summary, lang="en"):
    lines = [TITLES.get(lang, TITLES["en"]) + " (demo, 2026-12-18)"]
    for r in summary["items"]:
        lines.append(f"- {r['name']:<22} {r['score']:5.1f}  {r['band']}")
    lines.append(f"average {summary['average']:.1f} · top {summary['top']} · {summary['count']} items")
    return "\n".join(lines)

def chart_svg(summary=None):
    summary = summary or demo()
    rows = summary["items"]
    height = 90 + len(rows) * 44
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" viewBox="0 0 900 {height}">',
             '<rect width="900" height="100%" fill="#070b14"/>',
             f'<text x="36" y="44" font-family="sans-serif" font-size="26" font-weight="bold" fill="#f1f5f9">ARA 2058 — Climate Adaptation Futures Lab</text>',
             f'<text x="36" y="70" font-family="sans-serif" font-size="15" fill="#94a3b8">Adaptation priority (0-100) · demo 2026-12-18</text>']
    for i, r in enumerate(rows):
        y = 96 + i * 44
        w = r["score"] * 4.6
        parts.append(f'<text x="36" y="{y+20}" font-family="sans-serif" font-size="16" fill="#e2e8f0">{r["name"]}</text>')
        parts.append(f'<rect x="300" y="{y}" width="460" height="24" rx="12" fill="#1e293b"/>')
        parts.append(f'<rect x="300" y="{y}" width="{w:.1f}" height="24" rx="12" fill="{ACCENT}"/>')
        parts.append(f'<text x="776" y="{y+20}" font-family="sans-serif" font-size="17" font-weight="bold" fill="{ACCENT}">{r["score"]:.1f}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"

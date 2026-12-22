"""Inline SVG figures drawn from each repository's own components and the figures its page already states.
Colours come from the site's CSS variables, so light and dark themes both work."""
from html import escape

BOX_H, GAP, W = 64, 34, 1000


def _box(x, y, w, title, sub, kind):
    lines = sub.split("|") if sub else []
    t_y = y + (24 if lines else 37)
    txt = f'<text x="{x + w / 2:.0f}" y="{t_y}" class="dg-t">{escape(title)}</text>'
    for i, ln in enumerate(lines):
        txt += f'<text x="{x + w / 2:.0f}" y="{t_y + 18 + i * 15}" class="dg-s">{escape(ln)}</text>'
    return f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{BOX_H}" rx="10" class="dg-{kind}"/>{txt}'


def _row(steps, y, arrows=True, dashed=()):
    """steps: list of (title, sub with | for line breaks, kind in in|model|check|out). Returns svg, box centres."""
    n = len(steps)
    w = (W - GAP * (n - 1)) / n
    out, centres = "", []
    for i, (t, s, k) in enumerate(steps):
        x = i * (w + GAP)
        out += _box(x, y, w, t, s, k)
        centres.append(x + w / 2)
        if i and arrows:
            out += (f'<line x1="{x - GAP + 4:.0f}" y1="{y + BOX_H / 2}" x2="{x - 6:.0f}" y2="{y + BOX_H / 2}" '
                    f'class="dg-a{" dg-dash" if i in dashed else ""}" marker-end="url(#dg-arrow)"/>')
    return out, centres


def pipeline(label, steps, side=None, side_to=(), side_note="", dashed=()):
    """A left-to-right pipeline; side is an optional second row (dashed links to the boxes listed in side_to)."""
    top, centres = _row(steps, 10, dashed=dashed)
    h = BOX_H + 20
    extra = ""
    if side:
        y2 = BOX_H + 70
        row2, _ = _row(side, y2, arrows=False)
        extra = row2
        for i in side_to:
            extra += (f'<line x1="{centres[i]:.0f}" y1="{10 + BOX_H}" x2="{centres[i]:.0f}" y2="{y2}" '
                      f'class="dg-d"/>')
        if side_note:
            extra += f'<text x="{W / 2:.0f}" y="{y2 + BOX_H + 22}" class="dg-s">{escape(side_note)}</text>'
        h = y2 + BOX_H + (34 if side_note else 12)
    return (f'<svg class="dgm" viewBox="-4 0 {W + 8} {h}" role="img" aria-label="{escape(label)}">'
            '<defs><marker id="dg-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="dg-ah"/></marker></defs>'
            f'{top}{extra}</svg>')


def grouped_bars(label, groups, series, ymax=0.4):
    """groups: names on the x axis; series: list of (name, kind, values). Values labelled on each bar."""
    h, left, bottom, top = 260, 46, 40, 16
    plot_w, plot_h = W - left - 10, h - bottom - top
    gw = plot_w / len(groups)
    bw = min(70, gw / (len(series) + 1))
    out = ""
    for k in range(5):
        v = ymax * k / 4
        y = top + plot_h * (1 - v / ymax)
        out += (f'<line x1="{left}" x2="{W - 10}" y1="{y:.0f}" y2="{y:.0f}" class="dg-g"/>'
                f'<text x="{left - 8}" y="{y + 4:.0f}" class="dg-s" text-anchor="end">{v:.1f}</text>')
    for gi, g in enumerate(groups):
        x0 = left + gi * gw + (gw - bw * len(series)) / 2
        for si, (_name, kind, vals) in enumerate(series):
            v = vals[gi]
            bh = plot_h * v / ymax
            x = x0 + si * bw
            out += (f'<rect x="{x + 3:.0f}" y="{top + plot_h - bh:.0f}" width="{bw - 6:.0f}" height="{bh:.0f}" '
                    f'rx="3" class="dg-bar-{kind}"/>'
                    f'<text x="{x + bw / 2:.0f}" y="{top + plot_h - bh - 6:.0f}" class="dg-s">{v:.3f}</text>')
        out += f'<text x="{left + gi * gw + gw / 2:.0f}" y="{h - 14}" class="dg-t">{escape(g)}</text>'
    legend = "".join(f'<span><i class="dg-bar-{k}"></i>{escape(n)}</span>' for n, k, _ in series)
    return (f'<div class="dgchart"><svg class="dgm" viewBox="0 0 {W} {h}" role="img" aria-label="{escape(label)}">'
            f'{out}</svg><p class="dglegend">{legend}</p></div>')


# Real-time anomaly detection: components from the repository README architecture block.
ANOMALY_ARCH = pipeline(
    "Architecture: NAB replay producer to Kafka, Spark Structured Streaming, a DuckDB and dbt feature store, an LSTM "
    "autoencoder tracked in MLflow and FastAPI serving; Airflow schedules retraining and drift checks with Evidently.",
    [("NAB replay", "producer", "in"), ("Kafka", "Confluent Cloud", "in"),
     ("Spark Streaming", "sliding windows,|rolling features", "model"), ("Feature store", "DuckDB and dbt", "check"),
     ("LSTM autoencoder", "PyTorch, tracked|in MLflow", "model"), ("FastAPI", "serves saved model|artifacts, /predict", "out")],
    side=[("Airflow", "weekly retraining DAG, daily drift DAG", "check"), ("Evidently", "drift reports", "check")],
    side_note="Airflow schedules the weekly retraining and the daily Evidently drift check", dashed=(5,))

# Thresholds compared on the test split (figures stated on the page's Result line).
ANOMALY_THRESHOLDS = grouped_bars(
    "Test precision, recall and F1 for the fixed 95th-percentile threshold and the threshold tuned on validation",
    ["Precision", "Recall", "F1"],
    [("Fixed rule: 95th percentile of normal validation error", "in", [0.193, 0.242, 0.215]),
     ("Threshold tuned for F1 on validation", "out", [0.107, 0.347, 0.164])])

# 6G beam prediction: pipeline as the page and README describe it.
SIXG_ARCH = pipeline(
    "Pipeline: DeepMIMO ray-traced channels for three cities feed the Large Wireless Model with rank-4 LoRA adapters "
    "on its attention projections; the tuned model predicts the mmWave beam, then is exported to ONNX and quantized "
    "to INT8.",
    [("DeepMIMO channels", "ray-traced,|three cities", "in"), ("Large Wireless Model", "transformer for|wireless channels", "model"),
     ("LoRA adapters", "rank 4, attention|125K parameters (4.82%)", "check"), ("Tuned model", "predicts the beam,|76.8% top-1, Miami", "out"),
     ("ONNX export", "FP32, 5.05 ms|average on CPU", "model"), ("INT8", "size cut 69.5%,|2.5-point drop", "out")])


def fig(svg, caption):
    return (f'<figure class="dfig"><p class="dg-hint">Scroll sideways to see the whole diagram.</p>{svg}'
            f'<figcaption>{caption}</figcaption></figure>')


def paired_bars(label, rows, names, xmax=50):
    """Compact horizontal bars for a card. rows: (name, first %, second %); names: legend for the two groups."""
    w, left, row_h, scale = 360, 8, 58, 290 / xmax
    out = ""
    for i, (name, a, b) in enumerate(rows):
        y = 16 + i * row_h
        out += f'<text x="{left}" y="{y}" class="dg-t" style="text-anchor:start">{escape(name)}</text>'
        for j, (v, kind) in enumerate(((a, "out"), (b, "in"))):
            yy = y + 7 + j * 15
            out += (f'<rect x="{left}" y="{yy}" width="{v * scale:.0f}" height="12" rx="3" class="dg-bar-{kind}"/>'
                    f'<text x="{left + v * scale + 6:.0f}" y="{yy + 10}" class="dg-s" '
                    f'style="text-anchor:start">{v}%</text>')
    legend = "".join(f'<span><i class="dg-bar-{k}"></i>{escape(n)}</span>' for n, k in zip(names, ("out", "in")))
    return (f'<div class="pairchart"><svg viewBox="0 0 {w} {len(rows) * row_h}" role="img" '
            f'aria-label="{escape(label)}">{out}</svg><p class="dglegend">{legend}</p></div>')


# Figure 1 of the public ISTEP research brief (Liu, Khan and Evans, September 2026, CC BY-NC 4.0), redrawn.
ISTEP_ACTIVITIES = paired_bars(
    "Activities joined in first year, First-Year Exit Survey 2024 to 2026. Design teams: 30% of students who entered "
    "undeclared, 47% of direct-entry students. Discipline clubs: 11% and 14%. No activity: 28% and 29%.",
    [("Design teams", 30, 47), ("Discipline clubs", 11, 14), ("No activity at all", 28, 29)],
    ("Entered undeclared (n = 80)", "Entered a discipline directly (n = 622)"))

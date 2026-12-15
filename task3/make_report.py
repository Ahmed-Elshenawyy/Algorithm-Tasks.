from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Image, KeepTogether, Paragraph, SimpleDocTemplate, Table, TableStyle

styles = getSampleStyleSheet()
body_style = ParagraphStyle("Body", parent=styles["BodyText"], fontSize=8.8, leading=11.2, spaceAfter=3)
title_style = ParagraphStyle("TitleMain", parent=styles["Title"], fontSize=15, leading=18, spaceAfter=2)
heading_style = ParagraphStyle("SubHeading", parent=styles["Heading2"], fontSize=10.5, leading=12.5, spaceBefore=4, spaceAfter=2)
caption_style = ParagraphStyle("Caption", parent=body_style, fontSize=7.8, leading=9.5, textColor=colors.HexColor("#444444"))
bullet_style = ParagraphStyle("BulletItem", parent=body_style, leftIndent=10, bulletIndent=0, spaceAfter=2)
SQ = "<super>2</super>"

pdf_doc = SimpleDocTemplate(
    "report.pdf",
    pagesize=A4,
    leftMargin=1.6 * cm,
    rightMargin=1.6 * cm,
    topMargin=1.2 * cm,
    bottomMargin=1.1 * cm,
    title="Heap Sort vs Merge Sort vs Quicksort - Empirical Study",
    author="Ahmed Elshenawy",
)

story = [
    Paragraph("Comparative Analysis of O(n log n) Sorts: Heap, Merge & Quicksort", title_style),
    Paragraph("Algorithms Laboratory &middot; Heap Sort & Memory Hierarchy Report &middot; Ahmed Elshenawy", ParagraphStyle("Sub", parent=caption_style, alignment=1)),
]

story += [
    Paragraph("1. Research Question", heading_style),
    Paragraph(
        "Although Heap Sort, Merge Sort, and Quicksort share an average asymptotic complexity of &Theta;(n log n), "
        "their practical execution speeds diverge significantly. This study investigates <b>how these algorithms perform "
        "on randomized datasets and what underlying factors drive their runtime gaps</b> across both Python and compiled C++.",
        body_style,
    ),
]

story += [
    Paragraph("2. Implementation & Experimental Setup", heading_style),
    Paragraph(
        "<b>Algorithms:</b> Heap Sort utilizes 0-based binary heap operations (<font face='Courier'>max_heapify</font> and "
        "<font face='Courier'>build_max_heap</font>). Merge Sort follows a top-down recursive design, while Quicksort employs "
        "Lomuto partitioning with a last-element pivot and an explicit stack. Python implementations include instrumented variants "
        "that count exact key comparisons. <b>Verification:</b> All routines passed 11 unit tests covering edge cases, heap invariants, "
        "and stability checks. <b>Benchmarks:</b> Evaluated on random integers from n = 10<super>3</super> to 10<super>6</super> in Python "
        "and n = 10<super>3</super> to 10<super>7</super> in C++ (<font face='Courier'>-O2</font>), verified against <font face='Courier'>std::sort</font>.",
        body_style,
    ),
]

story += [
    Paragraph("3. Asymptotic & Constant-Factor Analysis", heading_style),
    Paragraph(
        "<b>Heap Sort:</b> Heap construction runs in O(n) time, followed by n&minus;1 extractions costing O(log n) each, yielding "
        "&Theta;(n log n) worst-case performance in O(1) auxiliary space (non-stable). <b>Merge Sort:</b> Satisfies T(n) = 2T(n/2) + n = "
        "&Theta;(n log n) deterministically using &Theta;(n) extra memory. <b>Quicksort:</b> Averages &Theta;(n log n) (~1.39 n log<sub>2</sub> n "
        f"comparisons) with O(log n) stack space and &Theta;(n{SQ}) worst-case bounds. Leading comparison constants are approximately "
        "1.0 for Merge Sort, 1.39 for Quicksort, and 2.0 for Heap Sort.",
        body_style,
    ),
]

story += [
    Paragraph("4. Experimental Results", heading_style),
    Image("results/fig_python.png", width=17.6 * cm, height=17.6 * cm * 4 / 11),
    Paragraph("Figure 1. Python scaling (left) and normalized comparison counts per n log<sub>2</sub> n (right) relative to theoretical constants.", caption_style),
    Image("results/fig_cpp.png", width=17.6 * cm, height=17.6 * cm * 4 / 11),
    Paragraph("Figure 2. C++ (-O2) runtime scaling (left) and nanoseconds per n log<sub>2</sub> n (right). The dashed line marks the 2 MiB L2 cache boundary.", caption_style),
]

summary_rows = [
    ["Metric", "Heap", "Merge", "Quick", "Built-in"],
    ["Python runtime, n = 1,000,000 (s)", "2.76", "1.95", "1.39", "0.19"],
    ["Python comparisons, n = 1,000,000 (millions)", "36.8", "18.7", "25.5", "\u2013"],
    ["C++ runtime, n = 100,000 (ms)", "4.1", "6.7", "5.7", "4.9"],
    ["C++ runtime, n = 10,000,000 (s)", "1.85", "0.94", "0.81", "0.67"],
]
metrics_tbl = Table(summary_rows, colWidths=[7.4 * cm, 2.3 * cm, 2.3 * cm, 2.3 * cm, 2.3 * cm])
metrics_tbl.setStyle(TableStyle([
    ("FONTSIZE", (0, 0), (-1, -1), 8.3),
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dde6f0")),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
    ("ALIGN", (1, 0), (-1, -1), "CENTER"),
    ("TOPPADDING", (0, 0), (-1, -1), 1.3),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 1.3),
]))
story += [KeepTogether([metrics_tbl, Paragraph("Table 1. Summary of key empirical measurements (Built-in = Python sorted() / C++ std::sort).", caption_style)])]

story.append(Paragraph("Key Analytical Insights", heading_style))
insights = [
    "<b>Consistent n log n Scaling:</b> Python log-log slopes (n &ge; 5,000) measured 1.17 (Heap), 1.10 (Merge), and 1.12 (Quick). Comparison ratios at n = 10<super>6</super> reached 1.85, 0.94, and 1.28 times n log<sub>2</sub> n, aligning closely with asymptotic constants.",
    "<b>Comparison Overhead Dominates Python:</b> Heap Sort performs roughly twice as many comparisons as Merge Sort, resulting in 1.41x–1.98x longer runtimes where interpreter dispatch overhead amplifies comparison counts.",
    "<b>Cache Locality Crossover in C++:</b> For n &le; 10<super>5</super>, Heap Sort outperformed both Merge and Quicksort (4.1 ms vs. 6.7 ms and 5.7 ms). Beyond n = 10<super>6</super>, its per-element cost climbed from 1.5 ns to 8 ns, making it 2.3x slower than Quicksort at n = 10<super>7</super>.",
    "<b>Memory Access Locality:</b> Sequential array scans in Merge Sort and Quicksort exploit CPU cache lines and hardware prefetchers, whereas Heap Sort's non-contiguous parent-child jumps trigger frequent cache misses once the working set exceeds the 2 MiB L2 cache.",
]
for item in insights:
    story.append(Paragraph(item, bullet_style, bulletText="\u2022"))

story += [
    Paragraph("5. Conclusion & Scope Limitations", heading_style),
    Paragraph(
        "Asymptotic equivalence does not guarantee identical real-world speed; constant comparison factors and cache locality "
        "dictate practical performance. Heap Sort provides strict O(n log n) worst-case bounds with O(1) auxiliary memory, making it "
        "ideal as an Introsort fallback rather than a primary general-purpose sort. <b>Limitations:</b> Benchmarks evaluated random "
        "integer keys on a shared cloud VM without hardware performance counters to directly measure cache-miss rates.",
        body_style,
    ),
]
pdf_doc.build(story)

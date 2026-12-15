from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Table, TableStyle

styles = getSampleStyleSheet()
body_style = ParagraphStyle("Body", parent=styles["BodyText"], fontSize=9, leading=11.5, spaceAfter=3)
title_style = ParagraphStyle("MainTitle", parent=styles["Title"], fontSize=15, leading=18, spaceAfter=2)
heading_style = ParagraphStyle("SubHeading", parent=styles["Heading2"], fontSize=11, leading=13, spaceBefore=5, spaceAfter=2)
caption_style = ParagraphStyle("Caption", parent=body_style, fontSize=8, leading=10, textColor=colors.HexColor("#444444"))
bullet_style = ParagraphStyle("BulletItem", parent=body_style, leftIndent=10, bulletIndent=0)

pdf_doc = SimpleDocTemplate(
    "report.pdf",
    pagesize=A4,
    leftMargin=1.6 * cm,
    rightMargin=1.6 * cm,
    topMargin=1.3 * cm,
    bottomMargin=1.2 * cm,
    title="Sorting Algorithms Empirical Benchmark",
    author="Ahmed Elshenawy",
)

elements = []
elements.append(Paragraph("Empirical Performance Benchmark: Insertion, Merge, Quick & Python sorted()", title_style))
elements.append(Paragraph("Algorithms Analysis &middot; Divide and Conquer Lab Report", ParagraphStyle("Sub", parent=caption_style, alignment=1)))

elements.append(Paragraph("1. Objective & Scope", heading_style))
elements.append(Paragraph(
    "This study evaluates how input ordering affects the runtime efficiency of five sorting approaches: "
    "<b>Insertion Sort</b>, <b>Merge Sort</b>, <b>Quicksort</b> (using a fixed last-element pivot), "
    "<b>Randomized Quicksort</b> (random pivot selection), and Python's native <b>sorted()</b> (Timsort). "
    "Each algorithm is tested across <b>sorted</b>, <b>reverse-sorted</b>, and <b>randomized</b> datasets to verify "
    "whether empirical scaling aligns with theoretical asymptotic bounds.", body_style))

elements.append(Paragraph("2. Experimental Methodology", heading_style))
elements.append(Paragraph(
    "All sorting routines reside in <font face='Courier'>sorts.py</font> and return a new sorted list without mutating inputs. "
    "Correctness and merge stability were verified against edge cases (empty, single-item, duplicates, negative numbers). "
    "Execution times were recorded via <font face='Courier'>time.perf_counter</font> taking the median of 5, 3, or 2 runs "
    "using a fixed PRNG seed across sizes n = 1,000 to 100,000. Quadratic configurations were capped at n = 10,000, and "
    "Quicksort utilizes an iterative explicit stack to prevent recursion depth overflow.", body_style))

elements.append(Paragraph("3. Theoretical Complexity Overview", heading_style))
elements.append(Paragraph(
    "<b>Insertion Sort:</b> Achieves &Theta;(n) on sorted inputs (single comparison, zero shifts per item), degrades to "
    "&Theta;(n<super>2</super>) with n(n-1)/2 shifts on reversed data, and averages &Theta;(n<super>2</super>) on random inputs. "
    "<b>Merge Sort:</b> Follows T(n) = 2T(n/2) + n, guaranteeing &Theta;(n log n) time across all distributions with O(n) auxiliary space. "
    "<b>Quicksort:</b> Averages &Theta;(n log n), but deterministic last-element pivoting hits T(n) = T(n-1) + n = &Theta;(n<super>2</super>) "
    "on ordered arrays; randomizing the pivot mitigates this pathology. <b>Timsort:</b> Exploits natural monotonic runs for O(n) "
    "best-case performance and O(n log n) worst-case scaling.", body_style))

elements.append(Paragraph("4. Results & Scaling Analysis", heading_style))
elements.append(Image("results/time_vs_n.png", width=17.8 * cm, height=17.8 * cm * 4.4 / 15))
elements.append(Paragraph("Figure 1. Median execution time vs. array size n (log-log scale). A slope near 1 indicates linear/linearithmic growth; slope ~2 indicates quadratic growth.", caption_style))

table_data = [
    ["Algorithm", "Sorted", "Reversed", "Random"],
    ["insertion", "1.01", "2.06", "2.04"],
    ["merge", "1.06", "1.09", "1.13"],
    ["quick (last pivot)", "2.03", "1.99", "1.11"],
    ["quick (random pivot)", "1.06", "1.07", "1.07"],
    ["python sorted()", "1.09", "1.06", "1.13"],
]
metrics_table = Table(table_data, colWidths=[4.2 * cm, 2.4 * cm, 2.4 * cm, 2.4 * cm])
metrics_table.setStyle(TableStyle([
    ("FONTSIZE", (0, 0), (-1, -1), 8.5),
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dde6f0")),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
    ("ALIGN", (1, 0), (-1, -1), "CENTER"),
    ("BACKGROUND", (2, 1), (3, 1), colors.HexColor("#ffe9e9")),
    ("BACKGROUND", (1, 3), (2, 3), colors.HexColor("#ffe9e9")),
    ("TOPPADDING", (0, 0), (-1, -1), 1.5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5),
]))

combined_layout = Table([[metrics_table, Image("results/random_vs_reference.png", width=7.4 * cm, height=7.4 * cm * 4.4 / 6.4)]],
                        colWidths=[11.6 * cm, 7.0 * cm])
combined_layout.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0)]))
elements.append(combined_layout)
elements.append(Paragraph("Table 1 (left). Log-log regression slopes for n &ge; 2,000 (highlighted cells denote quadratic behavior). "
                        "Figure 2 (right). Random-input runtimes plotted against c&middot;n<super>2</super> and c&middot;n log n reference curves.", caption_style))

elements.append(Paragraph("Key Empirical Findings", heading_style))
findings = [
    "<b>Linear Best Case:</b> Insertion Sort on pre-sorted inputs yielded a slope of 1.01 (0.006s at n = 100,000 vs. 0.096s for Merge Sort), confirming O(n) scaling.",
    "<b>Quadratic Degradation:</b> Insertion Sort exhibited ~2.0 slopes on reversed and random data. At n = 10,000, random input took 1.03s vs. 2.07s for reversed input (a 0.50 ratio matching theoretical average-case shift counts).",
    "<b>Pivot Vulnerability:</b> Deterministic last-pivot Quicksort achieved 0.096s on random data (n = 100,000) but degraded to O(n<super>2</super>) on sorted inputs (2.40s at n = 10,000). Random pivot selection restored O(n log n) speed (0.10s at n = 100,000).",
    "<b>Consistent Merge Sort:</b> Maintained stable slopes between 1.06 and 1.13 across all three input types regardless of initial ordering.",
    "<b>Native Timsort Advantage:</b> Python's <font face='Courier'>sorted()</font> ran ~10x faster than custom Merge Sort on random arrays (0.015s vs. 0.150s) and under 1ms on ordered sequences due to C-level optimization and run detection.",
]
for item in findings:
    elements.append(Paragraph(item, bullet_style, bulletText="\u2022"))

elements.append(Paragraph("5. Conclusion & Study Limitations", heading_style))
elements.append(Paragraph(
    "Empirical measurements confirm theoretical predictions across all tested distributions. For production workloads, "
    "built-in <font face='Courier'>sorted()</font> is optimal; when implementing custom routines, Merge Sort or Randomized "
    "Quicksort provide reliable O(n log n) guarantees, while Insertion Sort should be reserved for small or nearly sorted arrays. "
    "<b>Limitations:</b> Testing started at n = 1,000 (omitting the small-n regime where Insertion Sort excels), quadratic runs "
    "were capped at n = 10,000, and single-machine pure-Python timings reflect relative growth trends rather than cross-platform constants.", body_style))

pdf_doc.build(elements)

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont

pdfmetrics.registerFont(UnicodeCIDFont("HeiseiMin-W3"))

OUT = "/Users/shanjyun/Documents/Code/gitbub_profile/CV.pdf"

LABEL_COL_WIDTH = 1.3 * inch
BODY_COL_WIDTH = 5.7 * inch

name_style = ParagraphStyle("name", fontName="Times-Bold", fontSize=20, leading=24, textColor=colors.black)
title_style = ParagraphStyle("title", fontName="Times-Italic", fontSize=12, leading=14, textColor=colors.black, spaceAfter=10)
label_style = ParagraphStyle("label", fontName="Times-Bold", fontSize=9, leading=11, textColor=colors.black)
body_style = ParagraphStyle("body", fontName="Times-Roman", fontSize=10, leading=13, textColor=colors.black, spaceAfter=6)
body_style_jp = ParagraphStyle("body_jp", fontName="HeiseiMin-W3", fontSize=10, leading=13, textColor=colors.black, spaceAfter=6)
bullet_style = ParagraphStyle("bullet", fontName="Times-Roman", fontSize=10, leading=13, leftIndent=10, bulletIndent=0, spaceAfter=3)
entry_org_style = ParagraphStyle("entry_org", fontName="Times-Bold", fontSize=10, leading=12)
entry_role_style = ParagraphStyle("entry_role", fontName="Times-Italic", fontSize=10, leading=12, spaceAfter=4)
entry_date_style = ParagraphStyle("entry_date", fontName="Times-Roman", fontSize=10, leading=12, alignment=2)
pub_style = ParagraphStyle("pub", fontName="Times-Roman", fontSize=10, leading=13, spaceAfter=8)
pub_style_jp = ParagraphStyle("pub_jp", fontName="HeiseiMin-W3", fontSize=10, leading=13, spaceAfter=8)


def link(url, text=None):
    text = text or url
    href = url.replace("&", "&amp;")
    return f'<link href="{href}"><font color="blue"><u>{text}</u></font></link>'


def small_caps(text):
    return text.upper()


def label_cell(text):
    return Paragraph(small_caps(text), label_style)


def row(label, flowables):
    if not isinstance(flowables, list):
        flowables = [flowables]
    return [label_cell(label), flowables]


story = []

story.append(Paragraph("Shan-Jyun Wu", name_style))
story.append(Paragraph("Data Scientist | Software Engineer", title_style))

main_rows = []

contact_body = Paragraph(
    f'Email: {link("mailto:lightemit@gmail.com", "lightemit@gmail.com")}&nbsp;&nbsp;|&nbsp;&nbsp;'
    f'LinkedIn: {link("https://linkedin.com/in/shanjyunwu", "linkedin.com/in/shanjyunwu")}<br/>'
    f'GitHub: {link("https://github.com/shanjgit", "github.com/shanjgit")}&nbsp;&nbsp;|&nbsp;&nbsp;'
    f'Google Scholar: {link("https://scholar.google.com/citations?user=HGgJlxQAAAAJ&hl=en", "scholar.google.com/citations?user=HGgJlxQAAAAJ")}<br/>'
    f'Blog: {link("https://shanjabberwo.wordpress.com", "shanjabberwo.wordpress.com")}&nbsp;&nbsp;|&nbsp;&nbsp;Taiwan',
    body_style,
)
main_rows.append(row("Contact Information", contact_body))

research_body = Paragraph(
    "Applications of deep learning in education technology (generative/VAE-based sketch-tutoring systems "
    "for children); time-series modelling and classification for industrial/manufacturing applications; "
    "Statistical Mechanics; Condensed Matter Physics; Computational Physics.",
    body_style,
)
main_rows.append(row("Research Interests", research_body))

exp_entries = [
    ("ClickForce", "Data Scientist, Taipei, Taiwan", "Jun 2024 – Present", []),
    ("AUO", "Data Scientist, Taichung, Taiwan", "Nov 2020 – Feb 2024", []),
    (
        "National Taiwan University — Machine Discovery and Social Network Mining Laboratory",
        "Research Assistant",
        "2019 – 2020",
        [
            "Proposed VAE models that can teach kids to draw sketches.",
            "Built a web-based GUI and deployed the generative model using JavaScript and TensorFlow.js.",
            "Devised a CNN-Transformer VAE (an image-to-sequence deep learning model).",
            "Used t-SNE and beta-VAE techniques to analyse model stability.",
            "Published results at WAIE 2020.",
        ],
    ),
    (
        "Junyi Academy",
        "Volunteer, Taipei, Taiwan",
        "Aug 2018 – Nov 2018",
        ["Analysed user behaviour from over 1,000,000 logs using BigQuery and R."],
    ),
    (
        "National Tsing Hua University — Vision Science Lab",
        "Research Assistant",
        "2017 – 2018",
        [
            "Project: “Learning Playing Styles from Large-scale Users’ Demonstrations.”",
            "Built a CNN image classifier for an online racing game.",
            "Used Dataset Aggregation (DAgger), achieving over 90% accuracy.",
        ],
    ),
    (
        "National Tsing Hua University — Soft-Matter Physics Lab",
        "Research Assistant",
        "Sep 2016 – Jun 2017",
        ["Research on Zipf’s law and scaling properties in natural languages."],
    ),
    ("National Tsing Hua University — Precision Measurement Lab", "Research Assistant", "Oct 2013 – Jun 2015", []),
    (
        "National Tsing Hua University — Quantum Electrodynamics & Axiom Laboratory",
        "Research Assistant",
        "Feb 2011 – Sep 2013",
        [],
    ),
    (
        "National Tsing Hua University — Electromagnetics I, II",
        "Teaching Assistant, Autumn and Spring Semesters",
        "2011 – 2012",
        [],
    ),
    (
        "National Tsing Hua University — Physics Programmes for Gifted High School Students",
        "Teaching Assistant",
        "Jul 2008 – Aug 2010",
        ["TA for the course “General Physics Lab.”"],
    ),
]

exp_flowables = []
for org, role, dates, bullets in exp_entries:
    header_table = Table(
        [[Paragraph(org, entry_org_style), Paragraph(dates, entry_date_style)]],
        colWidths=[4.4 * inch, 1.3 * inch],
    )
    header_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    exp_flowables.append(header_table)
    exp_flowables.append(Paragraph(role, entry_role_style))
    for b in bullets:
        exp_flowables.append(Paragraph(f"• {b}", bullet_style))
    exp_flowables.append(Spacer(1, 4))

main_rows.append(row("Work Experience", exp_flowables))

main_table = Table(main_rows, colWidths=[LABEL_COL_WIDTH, BODY_COL_WIDTH])
main_table.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ("RIGHTPADDING", (0, 0), (0, -1), 10),
    ("RIGHTPADDING", (1, 0), (1, -1), 0),
    ("TOPPADDING", (0, 0), (-1, -1), 6),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ("LINEBELOW", (0, 0), (-1, -2), 0.5, colors.grey),
]))

doc = SimpleDocTemplate(
    OUT,
    pagesize=letter,
    leftMargin=0.75 * inch,
    rightMargin=0.75 * inch,
    topMargin=0.75 * inch,
    bottomMargin=0.75 * inch,
)

story.append(main_table)

# ---- page 2 ----
page2_rows = []

edu_body = Paragraph(
    "National Tsing Hua University<br/>"
    "MSc in Physics — 2011 – 2015<br/>"
    "BSc in Physics — 2007 – 2011",
    body_style,
)
page2_rows.append(row("Education", edu_body))

awards_body = [
    Paragraph("• College of Science Young Elite Scholarship (2011)", bullet_style),
    Paragraph("• Academic Excellence Award (2008, rank 2nd; 2010, rank 3rd)", bullet_style),
]
page2_rows.append(row("Awards", awards_body))

skills_body = Paragraph("XGBoost, Amazon Web Services (AWS), Deep Learning, Python, C++, C, Java", body_style)
page2_rows.append(row("Skills", skills_body))

cert_items = [
    "Algorithmic Toolbox (Coursera)",
    "edX Verified Certificate for Introduction to Computational Thinking and Data Science",
    "Machine Learning (Coursera)",
    "Neural Networks and Deep Learning (Coursera)",
    "Sequence Models (Coursera)",
    "Introduction to TensorFlow for Artificial Intelligence, Machine Learning, and Deep Learning (Coursera)",
]
cert_body = [Paragraph(f"• {c}", bullet_style) for c in cert_items]
page2_rows.append(row("Certifications", cert_body))

pub_entries = [
    (
        "“Foundations of classical electrodynamics, equivalence principle and cosmic interactions: a short "
        "exposition and an update”<br/>"
        "W.T. Ni, H.H. Mei, S.J. Wu, Modern Physics Letters A 28 (03), 1340013 (2013)",
        False,
    ),
    (
        "KAGRA Project Status Report<br/>"
        "日本物理学会講演概要集 69.1 (2014)",
        True,
    ),
    (
        "“Variational-autoencoder-based environment for interactive sketch tutoring aiming for kids”<br/>"
        "S.J. Wu, P.S. Lin, P.C. Huang, S.D. Lin, 2nd International Workshop on Artificial Intelligence and Education (2020)",
        False,
    ),
    (
        "“Self-organizing Pattern in Multilayer Network for Words and Syllables” (preprint)<br/>"
        f'L.M. Wang, S.T. Tsai, S.J. Wu, M.X. Tsai, D.W. Wang, Y.C. Su, T.M. Hong, '
        f'{link("https://arxiv.org/abs/2005.02087", "arXiv:2005.02087")} (2020)',
        False,
    ),
]
pub_body = []
for meta, is_jp in pub_entries:
    style = pub_style_jp if is_jp else pub_style
    pub_body.append(Paragraph(meta, style))
page2_rows.append(row("Publication List", pub_body))

open_course_items = [
    "MIT 6.006 Introduction to Algorithms",
    "DeepMind x UCL | Reinforcement Learning Course 2018 (YouTube series)",
    "MIT 8.05 Quantum Physics II",
    "MIT 8.06 Quantum Physics III",
    "MIT 8.333 Statistical Mechanics I",
    "Linear Algebra",
    "Mathematical Analysis",
    "Point Set Topology",
    "MIT 6.042J Mathematics For Computer Science",
]
open_course_body = [Paragraph(f"• {c}", bullet_style) for c in open_course_items]
page2_rows.append(row("Open Courses and Self-Study List", open_course_body))

page2_table = Table(page2_rows, colWidths=[LABEL_COL_WIDTH, BODY_COL_WIDTH])
page2_table.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ("RIGHTPADDING", (0, 0), (0, -1), 10),
    ("RIGHTPADDING", (1, 0), (1, -1), 0),
    ("TOPPADDING", (0, 0), (-1, -1), 6),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ("LINEBELOW", (0, 0), (-1, -2), 0.5, colors.grey),
]))

story.append(page2_table)

doc.build(story)
print("done")

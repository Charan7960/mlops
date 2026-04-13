"""Generate a polished PowerPoint presentation for the MLOps project."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# ─── Color Palette ──────────────────────────────────────────────────────────
BG_DARK    = RGBColor(0x0F, 0x17, 0x2A)   # Deep navy
ACCENT     = RGBColor(0x00, 0xB4, 0xD8)   # Cyan
ACCENT2    = RGBColor(0x90, 0xE0, 0xEF)   # Light cyan
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xCA, 0xCA, 0xCA)
GREEN      = RGBColor(0x06, 0xD6, 0xA0)   # Mint green
ORANGE     = RGBColor(0xFF, 0xB7, 0x03)   # Warm orange
PINK       = RGBColor(0xEF, 0x47, 0x6F)   # Coral pink

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)

# ─── Helpers ────────────────────────────────────────────────────────────────
def set_slide_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_shape_bar(slide, left, top, width, height, color):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape

def add_text_box(slide, left, top, width, height, text, font_size=18,
                 color=WHITE, bold=False, alignment=PP_ALIGN.LEFT, font_name="Calibri"):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return txBox

def add_bullet_slide(slide, items, left, top, width, height,
                     font_size=17, color=LIGHT_GRAY, bullet_color=ACCENT):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.font.name = "Calibri"
        p.space_after = Pt(10)
        p.level = 0
    return txBox

def section_title(slide, number, title):
    """Add a styled section number + title at the top."""
    # Number accent circle
    shape = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, Inches(0.6), Inches(0.45), Inches(0.65), Inches(0.65)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = ACCENT
    shape.line.fill.background()
    tf = shape.text_frame
    tf.word_wrap = False
    p = tf.paragraphs[0]
    p.text = str(number)
    p.font.size = Pt(22)
    p.font.color.rgb = BG_DARK
    p.font.bold = True
    p.font.name = "Calibri"
    p.alignment = PP_ALIGN.CENTER
    tf.paragraphs[0].space_before = Pt(4)

    # Title text
    add_text_box(slide, Inches(1.5), Inches(0.45), Inches(10), Inches(0.7),
                 title, font_size=30, color=WHITE, bold=True)
    # Thin accent line
    add_shape_bar(slide, Inches(0.6), Inches(1.25), Inches(11.5), Inches(0.04), ACCENT)

# ═════════════════════════════════════════════════════════════════════════════
#  SLIDE 1 — Title
# ═════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
set_slide_bg(slide, BG_DARK)

# Decorative top bar
add_shape_bar(slide, Inches(0), Inches(0), prs.slide_width, Inches(0.06), ACCENT)

# Title
add_text_box(slide, Inches(1), Inches(2.0), Inches(11), Inches(1.2),
             "Hyperparameter Tuning with MLflow",
             font_size=44, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)

# Subtitle
add_text_box(slide, Inches(1), Inches(3.3), Inches(11), Inches(0.7),
             "A Minimal MLOps Pipeline for Experiment Tracking & Model Selection",
             font_size=22, color=ACCENT2, alignment=PP_ALIGN.CENTER)

# Accent line
add_shape_bar(slide, Inches(5.5), Inches(4.2), Inches(2.3), Inches(0.05), ACCENT)

# Info
add_text_box(slide, Inches(1), Inches(4.6), Inches(11), Inches(0.5),
             "Tools: Python  •  scikit-learn  •  MLflow  •  Matplotlib",
             font_size=16, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# Bottom bar
add_shape_bar(slide, Inches(0), Inches(7.44), prs.slide_width, Inches(0.06), ACCENT)

# ═════════════════════════════════════════════════════════════════════════════
#  SLIDE 2 — Problem Statement
# ═════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)
section_title(slide, 1, "Problem Statement")

bullets = [
    "•  Manual hyperparameter tuning is time-consuming and error-prone",
    "•  No systematic way to track which parameters were tried",
    "•  Results of past experiments are lost without proper logging",
    "•  Difficult to compare models and reproduce best results",
    "•  Teams lack visibility into the experimentation process",
]
add_bullet_slide(slide, bullets, Inches(0.8), Inches(1.7), Inches(11), Inches(4.5),
                 font_size=20)

# Highlight box
box = add_shape_bar(slide, Inches(0.8), Inches(5.5), Inches(11.5), Inches(1.0), RGBColor(0x1A, 0x2A, 0x44))
add_text_box(slide, Inches(1.0), Inches(5.6), Inches(11), Inches(0.8),
             "❓ How do we systematically tune, track, and compare ML experiments?",
             font_size=19, color=ORANGE, bold=True, alignment=PP_ALIGN.CENTER)

# ═════════════════════════════════════════════════════════════════════════════
#  SLIDE 3 — Objective
# ═════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)
section_title(slide, 2, "Objective")

bullets = [
    "•  Build a minimal MLOps pipeline using Python and MLflow",
    "•  Automate hyperparameter tuning with Grid Search & Random Search",
    "•  Track all experiments — parameters, metrics, and models",
    "•  Identify the best-performing model automatically",
    "•  Visualize and compare results across all runs",
]
add_bullet_slide(slide, bullets, Inches(0.8), Inches(1.7), Inches(11), Inches(4.5),
                 font_size=20)

# ═════════════════════════════════════════════════════════════════════════════
#  SLIDE 4 — Technologies Used
# ═════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)
section_title(slide, 3, "Technologies Used")

# Tech cards — simple colored boxes
techs = [
    ("Python",        "Core language for ML pipeline",         ACCENT,  0.8),
    ("scikit-learn",  "ML models, tuning, evaluation",         GREEN,   3.9),
    ("MLflow",        "Experiment tracking & model registry",  ORANGE,  7.0),
    ("Matplotlib",    "Results visualization & plotting",      PINK,    10.1),
]

for name, desc, color, left in techs:
    # Card background
    card = add_shape_bar(slide, Inches(left), Inches(2.0), Inches(2.6), Inches(3.2),
                         RGBColor(0x1A, 0x2A, 0x44))
    # Color accent strip at top
    add_shape_bar(slide, Inches(left), Inches(2.0), Inches(2.6), Inches(0.08), color)
    # Name
    add_text_box(slide, Inches(left + 0.2), Inches(2.5), Inches(2.2), Inches(0.6),
                 name, font_size=22, color=color, bold=True, alignment=PP_ALIGN.CENTER)
    # Description
    add_text_box(slide, Inches(left + 0.2), Inches(3.3), Inches(2.2), Inches(1.2),
                 desc, font_size=14, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# ═════════════════════════════════════════════════════════════════════════════
#  SLIDE 5 — Methodology
# ═════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)
section_title(slide, 4, "Methodology")

# Two-column layout
# Left: Grid Search
add_text_box(slide, Inches(0.8), Inches(1.7), Inches(5), Inches(0.5),
             "Grid Search", font_size=24, color=ACCENT, bold=True)
grid_bullets = [
    "•  Exhaustively tries all combinations",
    "•  3 × 4 × 2 = 24 parameter combos",
    "•  Parameters: n_estimators, max_depth,",
    "   min_samples_split",
    "•  5-fold cross-validation",
    "•  Deterministic — guaranteed best in grid",
]
add_bullet_slide(slide, grid_bullets, Inches(0.8), Inches(2.3), Inches(5.2), Inches(4),
                 font_size=17)

# Divider
add_shape_bar(slide, Inches(6.4), Inches(1.7), Inches(0.04), Inches(4.8), ACCENT)

# Right: Random Search
add_text_box(slide, Inches(7.0), Inches(1.7), Inches(5), Inches(0.5),
             "Random Search", font_size=24, color=GREEN, bold=True)
random_bullets = [
    "•  Samples 15 random combinations",
    "•  Larger parameter space explored",
    "•  Adds: min_samples_leaf, max_features",
    "•  5-fold cross-validation",
    "•  Faster — often finds good results",
    "   with fewer evaluations",
]
add_bullet_slide(slide, random_bullets, Inches(7.0), Inches(2.3), Inches(5.5), Inches(4),
                 font_size=17)

# ═════════════════════════════════════════════════════════════════════════════
#  SLIDE 6 — Experiment Tracking
# ═════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)
section_title(slide, 5, "Experiment Tracking with MLflow")

items = [
    ("Parameters Logged",  "n_estimators, max_depth, min_samples_split,\nmin_samples_leaf, max_features", ACCENT),
    ("Metrics Logged",     "Accuracy, Precision (weighted), Recall (weighted)", GREEN),
    ("Artifacts Stored",   "Serialized sklearn model for every run,\nresults visualization plot", ORANGE),
    ("Tags",               "Search type (grid / random) for filtering", PINK),
]

for i, (label, desc, color) in enumerate(items):
    y = 1.7 + i * 1.3
    # Label box
    box = add_shape_bar(slide, Inches(0.8), Inches(y), Inches(3.2), Inches(0.9),
                        RGBColor(0x1A, 0x2A, 0x44))
    add_text_box(slide, Inches(1.0), Inches(y + 0.15), Inches(2.8), Inches(0.6),
                 label, font_size=18, color=color, bold=True)
    # Left accent bar
    add_shape_bar(slide, Inches(0.8), Inches(y), Inches(0.06), Inches(0.9), color)
    # Description
    add_text_box(slide, Inches(4.3), Inches(y + 0.15), Inches(8), Inches(0.6),
                 desc, font_size=16, color=LIGHT_GRAY)

# Total runs note
add_text_box(slide, Inches(0.8), Inches(6.3), Inches(11), Inches(0.5),
             "Total Runs Tracked: 39  (24 Grid + 15 Random)  +  1 Best Model Summary",
             font_size=17, color=ACCENT2, bold=True, alignment=PP_ALIGN.CENTER)

# ═════════════════════════════════════════════════════════════════════════════
#  SLIDE 7 — Results
# ═════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)
section_title(slide, 6, "Results — Best Model")

# Result cards
results = [
    ("Accuracy",  "96.67%", GREEN),
    ("Precision", "96.97%", ACCENT),
    ("Recall",    "96.67%", ORANGE),
]

for i, (metric, value, color) in enumerate(results):
    left = 1.2 + i * 3.8
    card = add_shape_bar(slide, Inches(left), Inches(1.8), Inches(3.2), Inches(2.2),
                         RGBColor(0x1A, 0x2A, 0x44))
    add_shape_bar(slide, Inches(left), Inches(1.8), Inches(3.2), Inches(0.07), color)
    add_text_box(slide, Inches(left), Inches(2.2), Inches(3.2), Inches(0.5),
                 metric, font_size=18, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, Inches(left), Inches(2.8), Inches(3.2), Inches(0.8),
                 value, font_size=42, color=color, bold=True, alignment=PP_ALIGN.CENTER)

# Best params
add_text_box(slide, Inches(0.8), Inches(4.5), Inches(11), Inches(0.5),
             "Best Model Parameters:", font_size=20, color=WHITE, bold=True)

param_lines = [
    "•  Model: RandomForestClassifier",
    "•  Only 1 misclassification out of 30 test samples (versicolor → virginica)",
    "•  Consistent high performance across accuracy, precision, and recall",
]
add_bullet_slide(slide, param_lines, Inches(0.8), Inches(5.1), Inches(11), Inches(2),
                 font_size=17)

# ═════════════════════════════════════════════════════════════════════════════
#  SLIDE 8 — Visualization
# ═════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)
section_title(slide, 7, "Visualization")

# Embed the results image if it exists
img_path = os.path.join("results", "results.png")
if os.path.exists(img_path):
    slide.shapes.add_picture(img_path, Inches(0.8), Inches(1.6), Inches(11.7), Inches(4.2))
    add_text_box(slide, Inches(0.8), Inches(6.1), Inches(11.7), Inches(0.5),
                 "Left: Accuracy across all 39 runs  •  Center: Best model metrics  •  Right: Confusion matrix",
                 font_size=14, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)
else:
    add_text_box(slide, Inches(1), Inches(3), Inches(11), Inches(1),
                 "[ Run mlops_pipeline.py first to generate results/results.png ]",
                 font_size=20, color=ORANGE, alignment=PP_ALIGN.CENTER)

# ═════════════════════════════════════════════════════════════════════════════
#  SLIDE 9 — Workflow
# ═════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)
section_title(slide, 8, "Pipeline Workflow")

# Flow steps
steps = [
    ("1", "Load Data",       "Iris dataset\n(150 samples)"),
    ("2", "Split",           "80% Train\n20% Test"),
    ("3", "Grid Search",     "24 combos\n5-fold CV"),
    ("4", "Random Search",   "15 combos\n5-fold CV"),
    ("5", "MLflow Log",      "Params, metrics\nmodels, tags"),
    ("6", "Best Model",      "Compare all\n39 runs"),
    ("7", "Visualize",       "Plots &\nconfusion matrix"),
]

for i, (num, title, desc) in enumerate(steps):
    left = 0.4 + i * 1.8
    # Circle
    circle = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, Inches(left + 0.35), Inches(2.2), Inches(0.8), Inches(0.8)
    )
    circle.fill.solid()
    circle.fill.fore_color.rgb = ACCENT
    circle.line.fill.background()
    tf = circle.text_frame
    p = tf.paragraphs[0]
    p.text = num
    p.font.size = Pt(20)
    p.font.color.rgb = BG_DARK
    p.font.bold = True
    p.alignment = PP_ALIGN.CENTER

    # Arrow (except last)
    if i < len(steps) - 1:
        add_text_box(slide, Inches(left + 1.2), Inches(2.3), Inches(0.6), Inches(0.5),
                     "→", font_size=24, color=ACCENT, bold=True, alignment=PP_ALIGN.CENTER)

    # Title
    add_text_box(slide, Inches(left), Inches(3.2), Inches(1.5), Inches(0.5),
                 title, font_size=14, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)
    # Desc
    add_text_box(slide, Inches(left), Inches(3.7), Inches(1.5), Inches(0.8),
                 desc, font_size=11, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# ═════════════════════════════════════════════════════════════════════════════
#  SLIDE 10 — Conclusion
# ═════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, BG_DARK)
section_title(slide, 9, "Conclusion")

bullets = [
    "•  Built a complete MLOps pipeline in a single Python file",
    "•  Automated hyperparameter tuning using Grid & Random Search",
    "•  Tracked 39 experiments with full logging via MLflow",
    "•  Best model achieved 96.67% accuracy on the Iris dataset",
    "•  MLflow UI provides interactive comparison of all runs",
    "•  Pipeline is reproducible and easily extensible",
]
add_bullet_slide(slide, bullets, Inches(0.8), Inches(1.7), Inches(11), Inches(4),
                 font_size=20)

# Key takeaway box
box = add_shape_bar(slide, Inches(0.8), Inches(5.3), Inches(11.5), Inches(1.2),
                    RGBColor(0x1A, 0x2A, 0x44))
add_shape_bar(slide, Inches(0.8), Inches(5.3), Inches(0.06), Inches(1.2), GREEN)
add_text_box(slide, Inches(1.2), Inches(5.4), Inches(10.5), Inches(0.4),
             "Key Takeaway", font_size=18, color=GREEN, bold=True)
add_text_box(slide, Inches(1.2), Inches(5.85), Inches(10.5), Inches(0.5),
             "MLflow transforms ad-hoc experimentation into a systematic, trackable, and reproducible MLOps workflow.",
             font_size=16, color=LIGHT_GRAY)

# Bottom bar
add_shape_bar(slide, Inches(0), Inches(7.44), prs.slide_width, Inches(0.06), ACCENT)

# ─── Save ───────────────────────────────────────────────────────────────────
output_path = "MLOps_Hyperparameter_Tuning.pptx"
prs.save(output_path)
print(f"✅ Presentation saved → {output_path}")

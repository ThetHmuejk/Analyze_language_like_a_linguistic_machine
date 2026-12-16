"""Generate an editable PowerPoint deck for the bilingual linguistics NLP project."""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "Bilingual_Linguistics_NLP_Slides.pptx"

NAVY = RGBColor(8, 20, 38)
NAVY_2 = RGBColor(18, 34, 58)
SKY = RGBColor(56, 189, 248)
TEAL = RGBColor(45, 212, 191)
GREEN = RGBColor(52, 211, 153)
AMBER = RGBColor(245, 158, 11)
VIOLET = RGBColor(139, 92, 246)
ROSE = RGBColor(244, 63, 94)
INDIGO = RGBColor(99, 102, 241)
WHITE = RGBColor(255, 255, 255)
INK = RGBColor(29, 39, 56)
MUTED = RGBColor(96, 108, 130)
LIGHT = RGBColor(246, 248, 252)
BORDER = RGBColor(215, 224, 236)
PALE_SKY = RGBColor(232, 246, 255)
PALE_TEAL = RGBColor(229, 250, 246)
PALE_GREEN = RGBColor(232, 250, 241)
PALE_AMBER = RGBColor(255, 246, 228)
PALE_VIOLET = RGBColor(242, 237, 255)
PALE_ROSE = RGBColor(255, 235, 240)
PALE_INDIGO = RGBColor(235, 236, 255)
CODE_BG = RGBColor(24, 35, 55)

FONT = "Aptos"
MYANMAR_FONT = "Myanmar Text"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)


def fill(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color


def line(shape, color=BORDER, width=1):
    shape.line.color.rgb = color
    shape.line.width = Pt(width)


def box(slide, x, y, w, h, bg=WHITE, border=BORDER, rounded=True):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h),
    )
    fill(shape, bg)
    line(shape, border, 1)
    return shape


def text(slide, x, y, w, h, value, size=18, color=INK, bold=False,
         align=PP_ALIGN.LEFT, font=FONT, valign=MSO_ANCHOR.MIDDLE):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = shape.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.vertical_anchor = valign
    frame.margin_left = Inches(0.03)
    frame.margin_right = Inches(0.03)
    p = frame.paragraphs[0]
    p.text = value
    p.alignment = align
    p.font.name = font
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    return shape


def shape_text(shape, value, size=15, color=INK, bold=False, align=PP_ALIGN.CENTER, font=FONT):
    frame = shape.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.margin_left = Inches(0.1)
    frame.margin_right = Inches(0.1)
    p = frame.paragraphs[0]
    p.text = value
    p.alignment = align
    p.font.name = font
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color


def bg(slide, dark=False):
    color = NAVY if dark else LIGHT
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    fill(shape, color)
    line(shape, color, 0)


def header(slide, section, title, subtitle, accent=SKY):
    pill = box(slide, 0.55, 0.32, 1.45, 0.34, accent, accent)
    shape_text(pill, section.upper(), 9, NAVY if accent in (SKY, TEAL, GREEN, AMBER) else WHITE, True)
    text(slide, 0.55, 0.78, 12.0, 0.55, title, 28, NAVY, True)
    text(slide, 0.57, 1.34, 12.0, 0.3, subtitle, 12, MUTED)
    rule = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.76), Inches(12.2), Inches(0.02))
    fill(rule, BORDER)
    line(rule, BORDER, 0)


def footer(slide, num):
    text(slide, 0.55, 7.13, 5.5, 0.2, "Bilingual Linguistics NLP Workbench", 8.5, MUTED)
    text(slide, 12.4, 7.11, 0.35, 0.2, f"{num:02d}", 9, MUTED, True, PP_ALIGN.RIGHT)


def card(slide, x, y, w, h, title, body, accent=SKY, pale=WHITE, myanmar=False):
    box(slide, x, y, w, h, pale, BORDER)
    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(0.07), Inches(h))
    fill(strip, accent)
    line(strip, accent, 0)
    text(slide, x + 0.22, y + 0.15, w - 0.36, 0.28, title, 13, accent, True)
    text(slide, x + 0.22, y + 0.52, w - 0.36, h - 0.62, body, 11.5, INK,
         False, valign=MSO_ANCHOR.TOP, font=MYANMAR_FONT if myanmar else FONT)


def bullets(slide, x, y, w, h, items, size=16):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = shape.text_frame
    frame.clear()
    frame.word_wrap = True
    for i, item in enumerate(items):
        p = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        p.text = f"• {item}"
        p.font.name = FONT
        p.font.size = Pt(size)
        p.font.color.rgb = INK
        p.space_after = Pt(8)


def codebox(slide, x, y, w, h, value, size=13, myanmar=False):
    box(slide, x, y, w, h, CODE_BG, CODE_BG)
    text(slide, x + 0.18, y + 0.12, w - 0.36, h - 0.24, value, size, RGBColor(218, 235, 255),
         False, font=MYANMAR_FONT if myanmar else "Consolas", valign=MSO_ANCHOR.TOP)


def new_slide(section=None, title=None, subtitle=None, accent=SKY, dark=False):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg(slide, dark)
    if title:
        header(slide, section or "NLP", title, subtitle or "", accent)
    return slide


# 1 — cover
slide = new_slide(dark=True)
for x, y, d, color in [(10.8, .4, 1.7, SKY), (12.0, 1.8, .9, TEAL), (10.5, 5.7, 1.25, VIOLET), (.1, 6.2, 1.0, GREEN)]:
    orb = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    fill(orb, color)
    line(orb, color, 0)
text(slide, .9, .95, 9.8, .45, "BILINGUAL COMPUTATIONAL LINGUISTICS", 13, SKY, True)
text(slide, .88, 1.55, 9.9, 1.0, "English + Burmese\nNLP Workbench", 38, WHITE, True)
text(slide, .9, 3.0, 9.0, .62, "A Tailwind CSS web application for morphological, syntactic, and semantic analysis", 18, RGBColor(207, 225, 245))
text(slide, .9, 3.82, 8.8, .42, "FastAPI  •  NLTK  •  spaCy  •  burmesenlp  •  editable PowerPoint", 13, RGBColor(167, 192, 222))
stages = [("Morphology", GREEN), ("Tokenization", SKY), ("POS", TEAL), ("Stopwords", AMBER), ("Chunking", VIOLET), ("NER", ROSE), ("WordNet", INDIGO)]
for i, (label, color) in enumerate(stages):
    x = .9 + (i % 4) * 2.7
    y = 4.72 + (i // 4) * .72
    pill = box(slide, x, y, 2.35, .46, color, color)
    shape_text(pill, label, 11.5, NAVY if color in (SKY, TEAL, GREEN, AMBER) else WHITE, True)
text(slide, .9, 6.55, 7.8, .28, "All slides are editable shapes and text boxes", 10.5, RGBColor(164, 188, 220))

# 2 — scope
slide = new_slide("scope", "Project scope", "Seven core NLP operations for two typologically different languages", SKY)
card(slide, .7, 2.0, 3.7, 1.3, "English", "Uses NLTK for tokenization, POS tagging, morphology, stopwords, and chunking; spaCy for NER.", SKY, PALE_SKY)
card(slide, 4.75, 2.0, 3.7, 1.3, "Burmese / Myanmar", "Uses burmesenlp for word and syllable segmentation, POS tagging, chunking, and gazetteer NER.", TEAL, PALE_TEAL, True)
card(slide, 8.8, 2.0, 3.7, 1.3, "Web interface", "Advanced Tailwind CSS dashboard with language switching, metrics, entity highlighting, and JSON export.", VIOLET, PALE_VIOLET)
for i, (name, color) in enumerate(stages):
    x = .95 + (i % 4) * 2.75
    y = 3.92 + (i // 4) * .58
    pill = box(slide, x, y, 2.35, .48, color, color)
    shape_text(pill, name, 9.5, NAVY if color in (SKY, TEAL, GREEN, AMBER) else WHITE, True)
bullets(slide, 1.0, 5.35, 11.3, 1.05, [
    "The goal is educational: every intermediate stage is visible and inspectable.",
    "The Burmese component explicitly explains syllable segmentation because spaces do not reliably separate words.",
], 17)
footer(slide, 2)

# 3 — architecture
slide = new_slide("architecture", "System architecture", "A FastAPI service connects the Tailwind interface to two language-specific engines", TEAL)
ui = box(slide, .75, 2.25, 3.15, 1.55, PALE_SKY, BORDER)
shape_text(ui, "Tailwind CSS\nbrowser interface", 18, NAVY, True)
api = box(slide, 5.05, 2.25, 3.15, 1.55, NAVY, NAVY)
shape_text(api, "FastAPI\n/api/analyze", 19, WHITE, True)
en = box(slide, 9.35, 1.8, 3.1, 1.15, PALE_TEAL, BORDER)
shape_text(en, "English engine\nNLTK + spaCy", 15, TEAL, True)
mm = box(slide, 9.35, 3.4, 3.1, 1.15, PALE_GREEN, BORDER)
shape_text(mm, "Burmese engine\nburmesenlp", 15, GREEN, True)
for x1, y1, x2, y2 in [(3.9, 3.0, 5.05, 3.0), (8.2, 2.8, 9.35, 2.35), (8.2, 3.2, 9.35, 3.95)]:
    conn = slide.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    conn.line.color.rgb = MUTED
    conn.line.width = Pt(2)
card(slide, 1.0, 4.75, 3.5, 1.15, "Frontend", "Language selector, input console, animated pipeline, metric cards, highlighted entities.", SKY, WHITE)
card(slide, 4.9, 4.75, 3.5, 1.15, "Backend", "One common JSON schema for both languages.", TEAL, WHITE)
card(slide, 8.8, 4.75, 3.5, 1.15, "Output", "Token, syllable, POS, morphology, chunk, entity, stopword, and WordNet semantic data.", GREEN, WHITE)
footer(slide, 3)

# 4 — language differences
slide = new_slide("comparison", "English and Burmese need different treatment", "The interface presents one schema, but the linguistic processing is language-aware", VIOLET)
rows = [
    ("Dimension", "English", "Burmese / Myanmar"),
    ("Word boundaries", "Spaces usually separate words", "Spaces do not reliably separate words"),
    ("Useful units", "word tokens", "word tokens + syllable tokens"),
    ("Grammar markers", "mostly separate function words", "postpositions and sentence-final particles"),
    ("NER", "trained statistical model", "rule/gazetteer matching"),
]
table = slide.shapes.add_table(5, 3, Inches(.85), Inches(2.0), Inches(11.65), Inches(3.25)).table
table.columns[0].width = Inches(2.25)
table.columns[1].width = Inches(4.3)
table.columns[2].width = Inches(5.1)
for r, row in enumerate(rows):
    for c, value in enumerate(row):
        cell = table.cell(r, c)
        cell.text = value
        cell.fill.solid()
        cell.fill.fore_color.rgb = VIOLET if r == 0 else WHITE
        for p in cell.text_frame.paragraphs:
            p.font.name = MYANMAR_FONT if c == 2 else FONT
            p.font.size = Pt(11.5)
            p.font.bold = r == 0 or c == 0
            p.font.color.rgb = WHITE if r == 0 else INK
card(slide, 1.4, 5.65, 10.55, .85, "Design principle", "Do not force both languages through exactly the same rules. Normalize the output shape, not the linguistic analysis.", TEAL, PALE_TEAL)
footer(slide, 4)

# 5 — tokenization
slide = new_slide("stage", "Tokenization", "Sentence, word, and syllable segmentation", SKY)
card(slide, .7, 2.0, 3.5, 1.35, "English example", "Professor Maria Lopez visited Stanford University.\n\nTokens: Professor | Maria | Lopez | visited | ...", SKY, PALE_SKY)
card(slide, 4.55, 2.0, 4.05, 1.35, "Burmese word tokens", "ဒေါ်အောင်ဆန်းစုကြည် | ရန်ကုန် | တက္ကသိုလ် | တွင် | စာသင် | ...", TEAL, PALE_TEAL, True)
card(slide, 8.95, 2.0, 3.65, 1.35, "Burmese syllables", "ဒေါ် + အောင် + ဆန်း + စု + ကြည်", GREEN, PALE_GREEN, True)
codebox(slide, 1.0, 4.15, 5.35, 1.65, "English\nsent_tokenize(text)\nword_tokenize(text)", 15)
codebox(slide, 6.95, 4.15, 5.35, 1.65, "Burmese\nword_tokenize(text)\nsyllable_tokenize(text)", 15, True)
footer(slide, 5)

# 6 — POS
slide = new_slide("stage", "Part-of-speech tagging", "Grammatical categories guide the rest of the pipeline", TEAL)
rows = [
    ("English token", "Tag", "Burmese token", "Tag"),
    ("researchers", "NNS", "ကျောင်းသား", "NOUN"),
    ("developing", "VBG", "စာသင်", "VERB"),
    ("Stanford", "NNP", "ရန်ကုန်", "PROPN"),
    ("in", "IN", "တွင်", "POSTP"),
]
table = slide.shapes.add_table(5, 4, Inches(.85), Inches(2.1), Inches(11.65), Inches(2.75)).table
for r, row in enumerate(rows):
    for c, value in enumerate(row):
        cell = table.cell(r, c)
        cell.text = value
        cell.fill.solid()
        cell.fill.fore_color.rgb = TEAL if r == 0 else WHITE
        for p in cell.text_frame.paragraphs:
            p.font.name = MYANMAR_FONT if c == 2 else FONT
            p.font.size = Pt(12)
            p.font.bold = r == 0
            p.font.color.rgb = NAVY if r == 0 else INK
card(slide, 1.25, 5.35, 4.8, .9, "English tags", "Penn Treebank tags such as NNP, NNS, VBD, VBG, JJ, and IN.", SKY, PALE_SKY)
card(slide, 7.2, 5.35, 4.8, .9, "Burmese tags", "Universal-style tags such as NOUN, PROPN, VERB, AUX, POSTP, PART, and SFP.", TEAL, PALE_TEAL, True)
footer(slide, 6)

# 7 — morphology
slide = new_slide("stage", "Morphological analysis", "Different morphological evidence in the two languages", GREEN)
card(slide, .75, 2.0, 5.55, 1.55, "English: stems and lemmas", "researchers → researcher\ndeveloping → develop\nlanguages → language\n\nThe app compares WordNet lemmas with Porter stems.", SKY, PALE_SKY)
card(slide, 6.8, 2.0, 5.55, 1.55, "Burmese: syllables and grammatical morphemes", "ကျောင်းသား → ကျောင်း + သား\nများ → plural marker\nတွင် → formal location postposition\nမယ် → future/prospective marker", GREEN, PALE_GREEN, True)
card(slide, 1.25, 4.35, 10.8, 1.15, "Important limitation", "For Burmese compounds, the first syllable is shown only as a root candidate. True morphological analysis requires dictionaries, context, and language-specific linguistic rules.", AMBER, PALE_AMBER, True)
footer(slide, 7)

# 8 — stopwords
slide = new_slide("stage", "Stopword and particle removal", "Separating frequent function words from content-bearing tokens", AMBER)
card(slide, .75, 2.0, 5.55, 1.55, "English", "Removed examples: in, the, were, that\n\nKept examples: researchers, developing, intelligent, systems", SKY, PALE_SKY)
card(slide, 6.8, 2.0, 5.55, 1.55, "Burmese", "Removed examples: တွင်, ခဲ့, သည်, သို့, ကြ, မယ်\n\nKept examples: ကျောင်းသား, စာကြည့်တိုက်, သွား", AMBER, PALE_AMBER, True)
bullets(slide, 1.15, 4.25, 11.0, 1.45, [
    "This stage is useful for keyword extraction and simple information retrieval.",
    "Particles can carry important grammatical meaning, so removal is an analytical choice rather than a universal preprocessing rule.",
], 16)
footer(slide, 8)

# 9 — chunking
slide = new_slide("stage", "Chunking", "Grouping tokens into larger phrase units", VIOLET)
card(slide, .75, 2.0, 5.55, 1.45, "English phrase chunks", "NP: Professor Maria Lopez\nVP: were developing\nPP: in California\nNP: intelligent systems", SKY, PALE_SKY)
card(slide, 6.8, 2.0, 5.55, 1.45, "Burmese phrase chunks", "NP: ဒေါ်အောင်ဆန်းစုကြည်\nNP: ကျောင်းသားများသည် (subject/topic)\nVP: ယူခဲ့သည်\nVP: သွားကြမယ်", VIOLET, PALE_VIOLET, True)
codebox(slide, 1.15, 4.15, 5.2, 1.55, "English grammar\nPP: {<IN|TO><DT>?<JJ.*>*<NN.*>+}\nVP: {<MD>?<VB.*><RB.*>*<VB.*>*}\nNP: {<DT>?<JJ.*>*<NN.*>+}", 11.5)
card(slide, 6.95, 4.15, 5.2, 1.55, "Burmese rule types", "NP — noun phrase\nVP — verb phrase\nPP — postpositional phrase", TEAL, PALE_TEAL, True)
footer(slide, 9)

# 10 — NER
slide = new_slide("stage", "Named entity recognition", "Finding and classifying names in both languages", ROSE)
card(slide, .75, 2.0, 5.55, 1.55, "English entities", "Maria Lopez → PERSON\nStanford University → ORG\nCalifornia → GPE\n\nModel: spaCy en_core_web_sm", ROSE, PALE_ROSE)
card(slide, 6.8, 2.0, 5.55, 1.55, "Burmese entities", "ဒေါ်အောင်ဆန်းစုကြည် → PERSON\nရန်ကုန်တက္ကသိုလ် → UNIVERSITY\n\nMethod: gazetteer/rule matching", TEAL, PALE_TEAL, True)
card(slide, 1.25, 4.3, 10.8, 1.15, "Accuracy note", "The Burmese NER demonstration is useful for education, but gazetteer NER can miss unknown names and spelling variations. A production system would need annotated training data and evaluation.", AMBER, PALE_AMBER, True)
footer(slide, 10)

# 11 — WordNet / semantic relations
slide = new_slide("stage", "WordNet and semantic relations", "Word senses, definitions, examples, and lexical relations", INDIGO)
card(slide, .75, 2.0, 5.55, 1.65, "English WordNet", "visited → lemma visit\nprofessor.n.01: someone who is a member of the faculty at a college or university\nRelations: synonyms, antonyms, hypernyms, hyponyms", INDIGO, PALE_INDIGO)
card(slide, 6.8, 2.0, 5.55, 1.65, "Burmese semantic bridge", "တက္ကသိုလ် → university\nကျောင်းသား → student\nစာကြည့်တိုက် → library\nသွား → go\n\nA small curated Burmese-to-English lexicon connects common words to WordNet concepts.", TEAL, PALE_TEAL, True)
card(slide, 1.0, 4.25, 5.45, 1.15, "What the panel shows", "Definitions, examples, synonyms, antonyms, broader concepts (hypernyms), narrower concepts (hyponyms), and coverage statistics.", SKY, PALE_SKY)
card(slide, 6.9, 4.25, 5.45, 1.15, "Honest limitation", "A complete Burmese WordNet is not bundled. Unmapped Burmese terms are reported instead of guessed, so coverage can be inspected and extended.", AMBER, PALE_AMBER, True)
footer(slide, 11)

# 12 — UI
slide = new_slide("interface", "Advanced Tailwind interface", "The UI is designed as an interactive linguistic laboratory", SKY)
browser = box(slide, .75, 2.0, 8.1, 4.55, WHITE, BORDER)
top = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(.75), Inches(2.0), Inches(8.1), Inches(.45))
fill(top, NAVY)
line(top, NAVY, 0)
for i, color in enumerate([ROSE, AMBER, GREEN]):
    dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(.95 + i * .22), Inches(2.17), Inches(.1), Inches(.1))
    fill(dot, color)
    line(dot, color, 0)
side = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(.75), Inches(2.45), Inches(1.8), Inches(4.1))
fill(side, PALE_SKY)
line(side, BORDER, 1)
text(slide, .98, 2.72, 1.3, .25, "Input console", 11, SKY, True)
inputbox = box(slide, .98, 3.12, 1.35, 1.25, WHITE, BORDER)
shape_text(inputbox, "English / Myanmar\ntext input", 9, MUTED, False)
run = box(slide, .98, 4.7, 1.35, .42, SKY, SKY)
shape_text(run, "Analyze", 9.5, NAVY, True)
text(slide, 2.9, 2.72, 4.7, .35, "Linguistic dashboard", 20, NAVY, True)
for i, label in enumerate(["Metrics", "Entities", "Morphology", "Chunks"]):
    item = box(slide, 2.9 + i * 1.28, 3.35, 1.1, .48, PALE_TEAL if i == 0 else WHITE, BORDER)
    shape_text(item, label, 8.5, TEAL if i == 0 else MUTED, True)
for i, value in enumerate(["19 words", "32 syllables", "2 entities"]):
    item = box(slide, 2.9 + i * 1.7, 4.15, 1.5, .7, PALE_SKY, BORDER)
    shape_text(item, value, 10, SKY, True)
result = box(slide, 2.9, 5.15, 5.05, .8, WHITE, BORDER)
shape_text(result, "JSON output • highlighted entities • POS tables • WordNet cards", 9.5, MUTED)
card(slide, 9.25, 2.15, 3.25, 1.2, "Advanced UI details", "Dark glassmorphism design, animated pipeline strip, sticky section navigation.", SKY, PALE_SKY)
card(slide, 9.25, 3.75, 3.25, 1.2, "Bilingual support", "Language toggle, Myanmar font loading, Burmese sample text, syllable output.", TEAL, PALE_TEAL, True)
card(slide, 9.25, 5.35, 3.25, .85, "Export", "Copy or download complete JSON.", GREEN, PALE_GREEN)
footer(slide, 12)

# 13 — sample output
slide = new_slide("results", "Sample output comparison", "The same dashboard summarizes both languages", GREEN)
rows = [
    ("Metric", "English sample", "Burmese sample"),
    ("Sentences", "2", "2"),
    ("Word tokens", "22", "19"),
    ("Syllables", "48 approx.", "32"),
    ("Stopwords / particles", "4", "8"),
    ("Chunks", "11", "7"),
    ("Entities", "3", "2"),
    ("WordNet terms", "11", "8"),
]
table = slide.shapes.add_table(8, 3, Inches(1.05), Inches(2.0), Inches(7.2), Inches(4.2)).table
for r, row in enumerate(rows):
    for c, value in enumerate(row):
        cell = table.cell(r, c)
        cell.text = value
        cell.fill.solid()
        cell.fill.fore_color.rgb = GREEN if r == 0 else WHITE
        for p in cell.text_frame.paragraphs:
            p.font.name = FONT
            p.font.size = Pt(11.5)
            p.font.bold = r == 0 or c == 0
            p.font.color.rgb = NAVY if r == 0 else INK
card(slide, 8.85, 2.0, 3.65, 1.25, "English entities", "Maria Lopez\nStanford University\nCalifornia", ROSE, PALE_ROSE)
card(slide, 8.85, 3.55, 3.65, 1.25, "Burmese entities", "ဒေါ်အောင်ဆန်းစုကြည်\nရန်ကုန်တက္ကသိုလ်", TEAL, PALE_TEAL, True)
card(slide, 8.85, 5.1, 3.65, .8, "Key idea", "Same output schema, language-specific engines.", GREEN, PALE_GREEN)
footer(slide, 13)

# 14 — run
slide = new_slide("setup", "How to run the project", "Local development commands", SKY)
codebox(slide, .8, 2.0, 6.4, 3.65, "python3 -m venv .venv\nsource .venv/bin/activate\npip install -r requirements.txt\npython -m spacy download en_core_web_sm\n\nuvicorn main:app --reload\n\n# open\nhttp://localhost:8000", 15)
card(slide, 7.65, 2.1, 4.65, 1.05, "Web interface", "Open the local URL and choose English or မြန်မာ.", SKY, PALE_SKY, True)
card(slide, 7.65, 3.45, 4.65, 1.05, "API endpoint", "POST /api/analyze with text and language.", TEAL, PALE_TEAL)
card(slide, 7.65, 4.8, 4.65, 1.05, "Slides", "Regenerate this deck with python slides/create_slides.py", GREEN, PALE_GREEN)
footer(slide, 14)

# 15 — limitations
slide = new_slide("limitations", "Limitations and responsible interpretation", "Educational NLP output should not be treated as perfect linguistic truth", AMBER)
card(slide, .85, 2.0, 5.65, 1.25, "Burmese analyzer", "Rule-based POS, chunking, gazetteer NER, and the small semantic lexicon are approximate and can miss unknown words, names, spellings, and domain-specific usage.", AMBER, PALE_AMBER, True)
card(slide, 6.85, 2.0, 5.65, 1.25, "English analyzer", "Statistical NLP can still make mistakes with unusual sentence structure, names, punctuation, or domain-specific vocabulary.", SKY, PALE_SKY)
card(slide, .85, 3.7, 5.65, 1.25, "Morphology", "English stemming and lemmatization are simplified. Burmese compound analysis requires richer lexical resources.", VIOLET, PALE_VIOLET)
card(slide, 6.85, 3.7, 5.65, 1.25, "Evaluation", "A production system needs annotated test data, accuracy metrics, error analysis, and review by fluent speakers.", TEAL, PALE_TEAL)
text(slide, 1.4, 5.7, 10.6, .48, "The project is designed to make NLP inspectable, explainable, and suitable for classroom demonstration.", 17, NAVY, True, PP_ALIGN.CENTER)
footer(slide, 15)

# 16 — close
slide = new_slide(dark=True)
text(slide, 1.0, .75, 11.3, .65, "Summary", 36, WHITE, True, PP_ALIGN.CENTER)
summary = [
    ("Morphology", "word structure, roots, syllables", GREEN),
    ("Tokenization", "sentences, words, syllables", SKY),
    ("POS tagging", "grammar labels", TEAL),
    ("Stopwords", "function words and particles", AMBER),
    ("Chunking", "noun, verb, and postpositional phrases", VIOLET),
    ("NER", "people, organizations, universities, places", ROSE),
    ("WordNet", "senses, definitions, semantic relations", INDIGO),
]
for i, (name, desc, color) in enumerate(summary):
    y = 1.58 + i * .62
    cardbg = box(slide, 1.6, y, 10.1, .46, NAVY_2, RGBColor(53, 72, 102))
    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.6), Inches(y), Inches(.08), Inches(.46))
    fill(strip, color)
    line(strip, color, 0)
    text(slide, 1.88, y + .08, 2.0, .25, name, 11.5, color, True)
    text(slide, 4.0, y + .08, 7.1, .25, desc, 11, RGBColor(218, 230, 244))
text(slide, 1.0, 6.25, 11.3, .42, "Questions / Live demonstration", 20, WHITE, True, PP_ALIGN.CENTER)
text(slide, 1.0, 6.75, 11.3, .25, "English + မြန်မာ NLP analysis in one editable project", 11, RGBColor(170, 193, 220), False, PP_ALIGN.CENTER, font=MYANMAR_FONT)

prs.save(OUTPUT)
print(OUTPUT)

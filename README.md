# Bilingual Linguistics NLP Workbench

An advanced Tailwind CSS web application for analyzing **English** and **Burmese/Myanmar** text.

## Included linguistic features

1. Morphological analysis
2. Tokenization
3. POS tagging
4. Stopword removal
5. Chunking
6. Named entity recognition
7. WordNet / semantic relations

## Technology

- **Frontend:** HTML, JavaScript, Tailwind CSS, custom glassmorphism dashboard
- **Backend:** FastAPI
- **English NLP:** NLTK + spaCy `en_core_web_sm` + WordNet lexical semantic relations
- **Burmese NLP:** `burmesenlp` rule-based word/syllable segmentation, POS tagging, chunking, gazetteer NER, and a curated educational Burmese-to-English semantic lexicon
- **Slides:** editable PowerPoint generated with `python-pptx`
- **Myanmar font:** Padauk, bundled in `static/fonts/` with its SIL Open Font License

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

NLTK data is downloaded automatically on first use.

## Run the web application

```bash
.venv\Scripts\Activate.ps1
uvicorn main:app --reload
```

On Windows, you can also run the helper script from the project folder:

```powershell
powershell -ExecutionPolicy Bypass -File .\run_windows.ps1
```

Open:

```text
http://localhost:8000
```

Choose **English** or **မြန်မာ**, load the example or paste your own text, then run the analysis.

## API usage

```bash
curl -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"language":"burmese","text":"ဒေါ်အောင်ဆန်းစုကြည် ရန်ကုန်တက္ကသိုလ်တွင် စာသင်ယူခဲ့သည်။"}'
```

Use `"language":"english"` for English text.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Editable slides

The editable 16-slide deck is:

```text
Bilingual_Linguistics_NLP_Slides.pptx
```

It can be opened and edited in PowerPoint, Google Slides, or LibreOffice Impress. To regenerate it after editing the slide-generation script:

```bash
python slides/create_slides.py
```

## Project structure

```text
linguistics_project/
├── main.py                         # FastAPI application
├── backend/
│   ├── analyzer.py                 # language dispatcher
│   ├── english.py                  # English NLTK/spaCy pipeline
│   ├── burmese.py                  # Burmese burmesenlp pipeline
│   ├── wordnet_analysis.py         # shared WordNet/semantic relation helpers
│   └── common.py                   # shared output helpers
├── static/
│   ├── index.html                  # Tailwind interface
│   ├── app.js                      # dashboard rendering and API calls
│   ├── styles.css                  # custom effects and Padauk font loading
│   └── fonts/                      # Padauk font files + OFL license
├── slides/create_slides.py         # editable slide deck generator
├── tests/test_analysis.py          # pipeline regression tests
├── requirements.txt
└── Bilingual_Linguistics_NLP_Slides.pptx
```

## Important linguistic limitation

The Burmese pipeline is **rule-based and gazetteer-based**. It is appropriate for education and demonstration, but it is not production-grade linguistic analysis. Unknown names, unusual spellings, domain-specific vocabulary, and complex morphology may be missed or approximated. A complete Burmese WordNet is not bundled; common Burmese words are connected to WordNet through a small curated Burmese-to-English educational lexicon, while unmapped terms are reported rather than guessed. The interface explicitly displays these limitations so results are interpreted responsibly.

## Tailwind note

This educational project loads Tailwind through the official CDN for easy setup. For a production deployment, compile Tailwind statically with a build step instead of using the CDN.

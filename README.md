# NLP Toolkit

A Streamlit web application for Natural Language Processing, powered by NLTK and HuggingFace Transformers.

## Features

- ** POS Tagging** — Identify parts of speech with color-coded visual tags
- ** Sentiment Analysis** — Detect emotional tone using VADER (handles emojis, slang, social media text)
- ** Named Entity Recognition** — Extract people, organizations, locations, and more
- ** Text Statistics** — Word frequency, readability metrics, lexical diversity, exportable reports
- ** AI Text Generation** — Creative text generation with DistilGPT-2 (82MB, runs locally, no API keys)
- ** Examples & Demo** — Pre-written sample texts for each feature

## Quick Start

```bash
# Option 1: One-command setup (macOS/Linux)
./run.sh

# Option 2: Manual setup
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python setup_nltk.py
streamlit run app.py
```

The app opens at `http://localhost:8501`.

## Project Structure

```
├── app.py                           # Main landing page
├── pages/
│   ├── pos_tagger.py                # POS tagging
│   ├── sentiment_analysis.py        # Sentiment analysis (VADER)
│   ├── named_entity_recognition.py  # NER
│   ├── text_statistics.py           # Text metrics & readability
│   ├── text_generation.py           # AI text generation (DistilGPT-2)
│   └── examples.py                  # Demo examples
├── utils/
│   └── nlp_backend.py               # Backend NLP utilities
├── .streamlit/
│   ├── config.toml                  # Theme & server config
│   └── pages.toml                   # Sidebar navigation labels
├── requirements.txt
├── setup_nltk.py                    # NLTK data downloader
└── run.sh                           # Quick start script
```

## Tech Stack

- **Streamlit** 1.53.1 — Web framework
- **NLTK** 3.9.2+ — Tokenization, POS tagging, NER, sentiment (VADER)
- **TextBlob** 0.19.0+ — Additional NLP utilities
- **HuggingFace Transformers** — DistilGPT-2 for text generation
- **PyTorch** — Model inference backend

## AI Text Generation

The app includes a local LLM (DistilGPT-2, 82MB) for creative text generation:

- Runs entirely on CPU, no GPU required
- No API keys or internet needed after first model download
- Adjustable parameters: temperature, top-k, top-p, max length
- Generate multiple variations from a single prompt

**Tips:** Lower temperature (0.3–0.5) for focused output, higher (0.8–1.2) for creative writing. The model downloads automatically on first use and is cached.

## Deployment

### Streamlit Cloud (easiest)
1. Push to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Select your repo and set main file to `app.py`

### Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN python setup_nltk.py
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

```bash
docker build -t nlp-toolkit .
docker run -p 8501:8501 nlp-toolkit
```

### HuggingFace Spaces
Create a new Space with SDK "Streamlit" and push your files. The app uses `app.py` as the entry point by default.

## Customization

**Theme:** Edit `.streamlit/config.toml` to change colors and fonts.

**Add a new page:** Create a file in `pages/` — Streamlit picks it up automatically.

**Change port:** `streamlit run app.py --server.port 8080`

## Troubleshooting

| Issue | Fix |
|-------|-----|
| Module not found | `pip install -r requirements.txt` |
| NLTK data missing | `python setup_nltk.py` |
| Port in use | `streamlit run app.py --server.port 8502` |
| Slow generation | Reduce max length, close other apps |
| Repetitive AI output | Increase temperature or top-k |

## License

MIT

## Acknowledgments

- [Streamlit](https://streamlit.io/)
- [NLTK](https://www.nltk.org/)
- [VADER Sentiment](https://github.com/cjhutto/vaderSentiment)
- [HuggingFace Transformers](https://huggingface.co/docs/transformers)

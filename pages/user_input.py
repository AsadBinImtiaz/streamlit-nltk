import streamlit as st
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

st.set_page_config(page_title="Short text for sentiment")

st.title("Short Text Sentiment (VADER)")

def ensure_vader():
    # Check if vader is already available locally
    try:
        nltk.data.find("sentiment/vader_lexicon.zip")
        return True
    except LookupError:
        try:
            nltk.download("vader_lexicon")
            nltk.data.find("sentiment/vader_lexicon.zip")
            return True
        except Exception as e:
            st.error(
                "VADER lexicon is not available and could not be downloaded (likely SSL/proxy issue). "
                "Install certificates or manually add vader_lexicon to your NLTK data folder."
            )
            st.caption(f"Details: {e}")
            return False

ok = ensure_vader()

text = st.text_input("Insert a text to analyze sentiment")

if text and ok:
    sia = SentimentIntensityAnalyzer()
    scores = sia.polarity_scores(text)

    # Color based on compound score
    compound = scores["compound"]
    if compound >= 0.05:
        color = "green"
        label = "Positive"
    elif compound <= -0.05:
        color = "red"
        label = "Negative"
    else:
        color = "gray"
        label = "Neutral"

    html_results = f"""
    <div style="padding:12px;border-radius:10px;border:1px solid #ddd;">
      <div><b>Label:</b> <span style="color:{color};">{label}</span></div>
      <div><b>Scores:</b> <span style="color:{color};">{scores}</span></div>
    </div>
    """
    st.markdown(html_results, unsafe_allow_html=True)

import streamlit as st
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

st.title("😊 Sentiment Analysis")
st.markdown("Analyze the emotional tone of your text using VADER")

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

st.markdown("""
VADER (Valence Aware Dictionary and sEntiment Reasoner) is specifically designed for social media text 
and works well with short texts, emojis, and slang.
""")

text = st.text_area(
    "Enter text to analyze sentiment:",
    placeholder="Type or paste your text here...",
    height=150,
    help="Enter any text to analyze its sentiment"
)

if text and ok:
    sia = SentimentIntensityAnalyzer()
    scores = sia.polarity_scores(text)

    # Color based on compound score
    compound = scores["compound"]
    if compound >= 0.05:
        color = "green"
        label = "Positive 😊"
        emoji = "✅"
    elif compound <= -0.05:
        color = "red"
        label = "Negative 😞"
        emoji = "❌"
    else:
        color = "gray"
        label = "Neutral 😐"
        emoji = "➖"

    st.success(f"{emoji} Sentiment: **{label}**")
    
    # Display compound score with progress bar
    st.subheader("Overall Sentiment Score")
    normalized_score = (compound + 1) / 2  # Convert from [-1, 1] to [0, 1]
    st.progress(normalized_score)
    st.caption(f"Compound Score: {compound:.3f} (Range: -1 to +1)")
    
    # Detailed scores
    st.divider()
    st.subheader("📊 Detailed Breakdown")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Positive", f"{scores['pos']:.1%}", delta=None)
    with col2:
        st.metric("Neutral", f"{scores['neu']:.1%}", delta=None)
    with col3:
        st.metric("Negative", f"{scores['neg']:.1%}", delta=None)
    
    # Visual representation
    st.divider()
    st.subheader("Visual Representation")
    
    html_results = f"""
    <div style="padding:20px;border-radius:10px;border:2px solid {color};background-color:rgba(0,0,0,0.02);">
      <h3 style="color:{color};margin-top:0;">Sentiment: {label}</h3>
      <div style="margin:10px 0;">
        <div style="display:flex;justify-content:space-between;margin-bottom:5px;">
          <span>Positive:</span>
          <span style="color:green;font-weight:bold;">{scores['pos']:.1%}</span>
        </div>
        <div style="background-color:#e0e0e0;border-radius:5px;height:20px;overflow:hidden;">
          <div style="background-color:green;height:100%;width:{scores['pos']*100}%;"></div>
        </div>
      </div>
      <div style="margin:10px 0;">
        <div style="display:flex;justify-content:space-between;margin-bottom:5px;">
          <span>Neutral:</span>
          <span style="color:gray;font-weight:bold;">{scores['neu']:.1%}</span>
        </div>
        <div style="background-color:#e0e0e0;border-radius:5px;height:20px;overflow:hidden;">
          <div style="background-color:gray;height:100%;width:{scores['neu']*100}%;"></div>
        </div>
      </div>
      <div style="margin:10px 0;">
        <div style="display:flex;justify-content:space-between;margin-bottom:5px;">
          <span>Negative:</span>
          <span style="color:red;font-weight:bold;">{scores['neg']:.1%}</span>
        </div>
        <div style="background-color:#e0e0e0;border-radius:5px;height:20px;overflow:hidden;">
          <div style="background-color:red;height:100%;width:{scores['neg']*100}%;"></div>
        </div>
      </div>
    </div>
    """
    st.markdown(html_results, unsafe_allow_html=True)

st.divider()
st.caption("💡 Tip: VADER works great with social media text, emojis, and informal language!")

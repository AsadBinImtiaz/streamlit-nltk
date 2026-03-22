import streamlit as st

st.set_page_config(
    page_title="NLP Toolkit",
    page_icon="🔤",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.sidebar.markdown("## 🔤 NLP Toolkit")
st.sidebar.caption("Natural Language Processing Suite")
st.sidebar.divider()

pages = [
    st.Page("pages/home.py", title="Home", icon="🏠", default=True),
    st.Page("pages/mood_visualizer.py", title="Mood Visualizer", icon="🎭"),
    st.Page("pages/sentiment_analysis.py", title="Sentiment Analysis", icon="😊"),
    st.Page("pages/named_entity_recognition.py", title="Entity Recognition", icon="🏷️"),
    st.Page("pages/pos_tagger.py", title="POS Tagger", icon="📝"),
    st.Page("pages/text_statistics.py", title="Text Statistics", icon="📊"),
    st.Page("pages/text_generation.py", title="AI Text Generation", icon="🤖"),
    st.Page("pages/examples.py", title="Examples & Demo", icon="💡"),
]

nav = st.navigation(pages)
nav.run()

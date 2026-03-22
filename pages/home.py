import streamlit as st

st.title("🔤 NLP Toolkit with NLTK")
st.markdown("### A comprehensive Natural Language Processing application")

st.markdown("""
Welcome to the NLP Toolkit! This application provides various text analysis features powered by NLTK and other NLP libraries.

#### Available Features:
- **🎭 Mood Visualizer**: See the emotional arc of any text as a color gradient
- **😊 Sentiment Analysis**: Analyze the emotional tone of text using VADER
- **🏷️ Entity Recognition**: Extract names, locations, and organizations
- **📝 POS Tagging**: Identify parts of speech in your text
- **📊 Text Statistics**: Get detailed statistics about your text
- **🤖 AI Text Generation**: Generate creative text using DistilGPT-2

#### How to Use:
1. Select a feature from the sidebar
2. Enter your text
3. Get instant analysis results

#### About:
This application uses NLTK (Natural Language Toolkit) for text processing and analysis,
plus a small AI model (DistilGPT-2) for text generation. All processing happens locally in real-time.
""")

st.divider()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Features", "6+", delta="NLP Tools")
with col2:
    st.metric("Processing", "Real-time", delta="Instant Results")
with col3:
    st.metric("Privacy", "100%", delta="Local Processing")
with col4:
    st.metric("AI Model", "82MB", delta="Tiny & Fast")

st.divider()

st.info("👈 Select a feature from the sidebar to get started!")

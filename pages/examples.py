import streamlit as st

st.title("💡 Examples & Demo")
st.markdown("Try these example texts to see the NLP features in action. Use the copy button in the top-right corner of each code block.")

# Example texts
examples = {
    "Sentiment Analysis": {
        "Positive": "I absolutely love this new phone! The camera quality is amazing and the battery lasts all day. Best purchase ever! 😊",
        "Negative": "This product is terrible. It broke after just two days and customer service was unhelpful. Very disappointed. 😞",
        "Neutral": "The package arrived on Tuesday. It contains three items as described in the listing.",
        "Mixed": "The food was delicious but the service was slow. Great atmosphere though! 🍕"
    },
    "Named Entity Recognition": {
        "News Article": "Apple Inc. announced that CEO Tim Cook will visit their headquarters in Cupertino, California next Monday. The company plans to unveil new products at the Steve Jobs Theater.",
        "Business": "Microsoft Corporation and Amazon Web Services are competing for a $10 billion contract with the Pentagon. The deal was announced in Washington D.C. last week.",
        "Travel": "I visited the Eiffel Tower in Paris, France last summer. Then I flew to Tokyo, Japan and stayed at the Grand Hyatt Hotel.",
        "Sports": "LeBron James led the Los Angeles Lakers to victory at the Staples Center. The game was broadcast on ESPN."
    },
    "POS Tagging": {
        "Simple": "The quick brown fox jumps over the lazy dog.",
        "Complex": "Although she had been studying diligently, the extremely difficult examination challenged her comprehension significantly.",
        "Questions": "What are you doing? Where did you go yesterday? Why haven't you finished your homework?",
        "Commands": "Please close the door. Don't forget to turn off the lights. Remember to lock the windows."
    },
    "Text Statistics": {
        "Short": "Hello world! This is a test.",
        "Medium": "Natural language processing is a fascinating field of artificial intelligence. It enables computers to understand, interpret, and generate human language in valuable ways.",
        "Long": "Natural language processing (NLP) is a subfield of linguistics, computer science, and artificial intelligence concerned with the interactions between computers and human language. In particular, it focuses on how to program computers to process and analyze large amounts of natural language data. The goal is a computer capable of understanding the contents of documents, including the contextual nuances of the language within them. The technology can then accurately extract information and insights contained in the documents as well as categorize and organize the documents themselves."
    },
    "AI Text Generation": {
        "Story Start": "Once upon a time in a distant galaxy",
        "Sci-Fi": "In the year 2150, humanity discovered",
        "Mystery": "The detective examined the crime scene carefully and noticed",
        "Adventure": "The explorer ventured deep into the ancient temple where",
        "Dialogue": "The conversation between the two scientists began with",
        "Technical": "The new artificial intelligence system was designed to"
    }
}

st.markdown("---")

tab1, tab2, tab3, tab4, tab5 = st.tabs(["😊 Sentiment", "🏷️ Entities", "📝 POS Tags", "📊 Statistics", "🤖 AI Generation"])

with tab1:
    st.subheader("Sentiment Analysis Examples")
    for category, text in examples["Sentiment Analysis"].items():
        with st.expander(f"📄 {category} Example"):
            st.code(text, language=None)

with tab2:
    st.subheader("Named Entity Recognition Examples")
    for category, text in examples["Named Entity Recognition"].items():
        with st.expander(f"📄 {category} Example"):
            st.code(text, language=None)

with tab3:
    st.subheader("POS Tagging Examples")
    for category, text in examples["POS Tagging"].items():
        with st.expander(f"📄 {category} Example"):
            st.code(text, language=None)

with tab4:
    st.subheader("Text Statistics Examples")
    for category, text in examples["Text Statistics"].items():
        with st.expander(f"📄 {category} Example"):
            st.code(text, language=None)

with tab5:
    st.subheader("AI Text Generation Examples")
    for category, text in examples["AI Text Generation"].items():
        with st.expander(f"🤖 {category} Prompt"):
            st.code(text, language=None)

st.markdown("---")

st.subheader("💡 Tips for Best Results")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **Sentiment Analysis:**
    - Works best with opinionated text
    - Handles emojis and emoticons
    - Good for social media content
    - Understands emphasis (!!!, ???)
    """)
    st.markdown("""
    **POS Tagging:**
    - Use complete sentences
    - Proper punctuation helps
    - Works with various sentence types
    - Handles complex grammar
    """)

with col2:
    st.markdown("""
    **Named Entity Recognition:**
    - Include proper nouns
    - Use capitalization correctly
    - Works best with formal text
    - Identifies multiple entity types
    """)
    st.markdown("""
    **Text Statistics:**
    - Longer texts = better insights
    - Provides readability metrics
    - Analyzes word frequency
    - Exports detailed reports
    """)
    st.markdown("""
    **AI Text Generation:**
    - Start with clear prompts
    - Be specific about context
    - Adjust temperature for creativity
    - Try multiple variations
    """)

st.markdown("---")

st.subheader("🚀 Quick Start Guide")

st.markdown("""
1. **Choose a feature** from the sidebar
2. **Copy an example** using the copy icon in the top-right of each block
3. **Paste and analyze** to see instant results
4. **Experiment** with different texts to explore capabilities
""")

st.info("👈 Navigate to any feature page from the sidebar to get started!")

import streamlit as st
import nltk
from nltk import word_tokenize, sent_tokenize
from nltk.probability import FreqDist
from collections import Counter
import string

st.title("📊 Text Statistics")
st.markdown("Get comprehensive statistics and insights about your text")

def ensure_nltk_data():
    """Ensure required NLTK data is available"""
    required = ['punkt', 'punkt_tab', 'stopwords']
    for package in required:
        try:
            nltk.data.find(f'tokenizers/{package}')
        except LookupError:
            try:
                nltk.download(package, quiet=True)
            except:
                pass

ensure_nltk_data()

try:
    from nltk.corpus import stopwords
    stop_words = set(stopwords.words('english'))
except:
    stop_words = set()

text = st.text_area(
    "Enter text to analyze:",
    placeholder="Type or paste your text here...",
    height=200,
    help="Enter any text to get detailed statistics"
)

if text:
    try:
        # Basic tokenization
        sentences = sent_tokenize(text)
        words = word_tokenize(text)
        
        # Filter words (remove punctuation)
        words_only = [word.lower() for word in words if word.isalnum()]
        
        # Remove stopwords
        content_words = [word for word in words_only if word not in stop_words]
        
        # Character analysis
        chars = len(text)
        chars_no_spaces = len(text.replace(" ", ""))
        
        # Basic metrics
        st.subheader("📝 Basic Metrics")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Characters", f"{chars:,}")
            st.caption(f"Without spaces: {chars_no_spaces:,}")
        
        with col2:
            st.metric("Words", f"{len(words_only):,}")
            st.caption(f"Content words: {len(content_words):,}")
        
        with col3:
            st.metric("Sentences", len(sentences))
            avg_words = len(words_only) / len(sentences) if sentences else 0
            st.caption(f"Avg words/sentence: {avg_words:.1f}")
        
        with col4:
            unique_words = len(set(words_only))
            st.metric("Unique Words", unique_words)
            lexical_diversity = unique_words / len(words_only) if words_only else 0
            st.caption(f"Diversity: {lexical_diversity:.2%}")
        
        # Word length analysis
        st.divider()
        st.subheader("📏 Word Length Analysis")
        
        word_lengths = [len(word) for word in words_only]
        avg_word_length = sum(word_lengths) / len(word_lengths) if word_lengths else 0
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Average Word Length", f"{avg_word_length:.1f} chars")
        
        with col2:
            st.metric("Shortest Word", min(word_lengths) if word_lengths else 0)
        
        with col3:
            st.metric("Longest Word", max(word_lengths) if word_lengths else 0)
        
        # Word frequency
        st.divider()
        st.subheader("🔤 Most Common Words")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**All Words**")
            freq_all = Counter(words_only).most_common(10)
            for word, count in freq_all:
                percentage = (count / len(words_only)) * 100
                st.write(f"**{word}**: {count} ({percentage:.1f}%)")
        
        with col2:
            st.markdown("**Content Words (no stopwords)**")
            freq_content = Counter(content_words).most_common(10)
            for word, count in freq_content:
                percentage = (count / len(content_words)) * 100 if content_words else 0
                st.write(f"**{word}**: {count} ({percentage:.1f}%)")
        
        # Character frequency
        st.divider()
        st.subheader("🔠 Character Analysis")
        
        char_freq = Counter(text.lower())
        letters_only = {char: count for char, count in char_freq.items() if char.isalpha()}
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Letters", sum(letters_only.values()))
        
        with col2:
            digits = sum(1 for char in text if char.isdigit())
            st.metric("Digits", digits)
        
        with col3:
            punctuation = sum(1 for char in text if char in string.punctuation)
            st.metric("Punctuation", punctuation)
        
        # Most common letters
        with st.expander("📊 Most Common Letters"):
            most_common_letters = Counter(letters_only).most_common(10)
            for letter, count in most_common_letters:
                percentage = (count / sum(letters_only.values())) * 100
                st.write(f"**{letter.upper()}**: {count} ({percentage:.1f}%)")
        
        # Readability metrics
        st.divider()
        st.subheader("📖 Readability Metrics")
        
        # Flesch Reading Ease approximation
        syllables = sum(max(1, len([c for c in word if c in 'aeiou'])) for word in words_only)
        avg_syllables_per_word = syllables / len(words_only) if words_only else 0
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Avg Syllables/Word", f"{avg_syllables_per_word:.2f}")
        
        with col2:
            st.metric("Avg Words/Sentence", f"{avg_words:.1f}")
        
        # Sentence length distribution
        with st.expander("📏 Sentence Length Distribution"):
            sentence_lengths = [len(word_tokenize(sent)) for sent in sentences]
            for idx, length in enumerate(sentence_lengths[:10], 1):
                st.write(f"Sentence {idx}: {length} words")
            if len(sentences) > 10:
                st.caption(f"... and {len(sentences) - 10} more sentences")
        
        # Export data
        st.divider()
        st.subheader("💾 Export Statistics")
        
        stats_text = f"""
TEXT STATISTICS REPORT
{'='*50}

BASIC METRICS:
- Total Characters: {chars:,}
- Characters (no spaces): {chars_no_spaces:,}
- Total Words: {len(words_only):,}
- Content Words: {len(content_words):,}
- Sentences: {len(sentences)}
- Unique Words: {unique_words}
- Lexical Diversity: {lexical_diversity:.2%}

WORD LENGTH:
- Average: {avg_word_length:.1f} characters
- Shortest: {min(word_lengths) if word_lengths else 0}
- Longest: {max(word_lengths) if word_lengths else 0}

READABILITY:
- Avg Words/Sentence: {avg_words:.1f}
- Avg Syllables/Word: {avg_syllables_per_word:.2f}

TOP 10 WORDS:
"""
        for word, count in freq_content[:10]:
            stats_text += f"- {word}: {count}\n"
        
        st.download_button(
            label="📥 Download Statistics Report",
            data=stats_text,
            file_name="text_statistics.txt",
            mime="text/plain"
        )
        
    except Exception as e:
        st.error(f"Error analyzing text: {str(e)}")
        st.info("Make sure NLTK data is properly installed.")

st.divider()
st.caption("💡 Tip: Longer texts provide more accurate statistical insights.")

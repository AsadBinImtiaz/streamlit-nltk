import streamlit as st
import nltk
from nltk import pos_tag, word_tokenize

st.title("📝 Part-of-Speech Tagging")
st.markdown("Identify grammatical parts of speech in your text")

def ensure_nltk_data():
    """Ensure required NLTK data is available"""
    required = ['punkt', 'averaged_perceptron_tagger', 'punkt_tab', 'averaged_perceptron_tagger_eng']
    for package in required:
        try:
            nltk.data.find(f'tokenizers/{package}')
        except LookupError:
            try:
                nltk.download(package, quiet=True)
            except:
                pass

ensure_nltk_data()

# POS tag descriptions
pos_descriptions = {
    'NN': 'Noun, singular',
    'NNS': 'Noun, plural',
    'NNP': 'Proper noun, singular',
    'NNPS': 'Proper noun, plural',
    'VB': 'Verb, base form',
    'VBD': 'Verb, past tense',
    'VBG': 'Verb, gerund/present participle',
    'VBN': 'Verb, past participle',
    'VBP': 'Verb, non-3rd person singular present',
    'VBZ': 'Verb, 3rd person singular present',
    'JJ': 'Adjective',
    'JJR': 'Adjective, comparative',
    'JJS': 'Adjective, superlative',
    'RB': 'Adverb',
    'RBR': 'Adverb, comparative',
    'RBS': 'Adverb, superlative',
    'PRP': 'Personal pronoun',
    'PRP$': 'Possessive pronoun',
    'DT': 'Determiner',
    'IN': 'Preposition/subordinating conjunction',
    'CC': 'Coordinating conjunction',
    'CD': 'Cardinal number',
    'MD': 'Modal',
    'TO': 'to',
    'UH': 'Interjection',
}

text = st.text_area(
    "Enter text to analyze:",
    placeholder="Type or paste your text here...",
    height=150,
    help="Enter any English text to see its part-of-speech tags"
)

if text:
    try:
        # Tokenize and tag
        tokens = word_tokenize(text)
        tagged = pos_tag(tokens)
        
        st.success(f"✅ Analyzed {len(tokens)} tokens")
        
        # Display results in a nice format
        st.subheader("Tagged Results")
        
        # Create colored HTML output
        html_output = '<div style="line-height: 2.5; font-size: 16px;">'
        for word, tag in tagged:
            description = pos_descriptions.get(tag, tag)
            html_output += f'<span style="background-color: #e3f2fd; padding: 5px 10px; margin: 3px; border-radius: 5px; display: inline-block;">'
            html_output += f'<strong>{word}</strong> <span style="color: #1976d2; font-size: 12px;">({tag})</span>'
            html_output += f'</span> '
        html_output += '</div>'
        
        st.markdown(html_output, unsafe_allow_html=True)
        
        # Statistics
        st.divider()
        st.subheader("📊 Statistics")
        
        col1, col2, col3 = st.columns(3)
        
        nouns = sum(1 for _, tag in tagged if tag.startswith('NN'))
        verbs = sum(1 for _, tag in tagged if tag.startswith('VB'))
        adjectives = sum(1 for _, tag in tagged if tag.startswith('JJ'))
        
        with col1:
            st.metric("Nouns", nouns)
        with col2:
            st.metric("Verbs", verbs)
        with col3:
            st.metric("Adjectives", adjectives)
        
        # Detailed breakdown
        with st.expander("📋 Detailed Tag Breakdown"):
            tag_counts = {}
            for _, tag in tagged:
                tag_counts[tag] = tag_counts.get(tag, 0) + 1
            
            for tag, count in sorted(tag_counts.items(), key=lambda x: x[1], reverse=True):
                description = pos_descriptions.get(tag, "Other")
                st.write(f"**{tag}** ({description}): {count}")
                
    except Exception as e:
        st.error(f"Error processing text: {str(e)}")
        st.info("Make sure NLTK data is properly installed. Try restarting the app.")

st.divider()
st.caption("💡 Tip: POS tagging helps understand the grammatical structure of sentences.")

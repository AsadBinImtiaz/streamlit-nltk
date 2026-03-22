import streamlit as st
import nltk
from nltk import ne_chunk, pos_tag, word_tokenize
from nltk.tree import Tree

st.title("🏷️ Named Entity Recognition")
st.markdown("Extract and identify named entities from text")

def ensure_nltk_data():
    """Ensure required NLTK data is available"""
    required = ['punkt', 'averaged_perceptron_tagger', 'maxent_ne_chunker', 'words', 
                'punkt_tab', 'averaged_perceptron_tagger_eng', 'maxent_ne_chunker_tab']
    for package in required:
        try:
            nltk.data.find(f'tokenizers/{package}')
        except LookupError:
            try:
                nltk.download(package, quiet=True)
            except:
                pass

ensure_nltk_data()

st.markdown("""
Named Entity Recognition (NER) identifies and classifies named entities in text into predefined categories 
such as person names, organizations, locations, and more.
""")

# Entity type descriptions
entity_descriptions = {
    'PERSON': ('👤', 'People, including fictional characters'),
    'ORGANIZATION': ('🏢', 'Companies, agencies, institutions'),
    'GPE': ('🌍', 'Geopolitical entities (countries, cities, states)'),
    'LOCATION': ('📍', 'Non-GPE locations, mountain ranges, bodies of water'),
    'DATE': ('📅', 'Absolute or relative dates or periods'),
    'TIME': ('⏰', 'Times smaller than a day'),
    'MONEY': ('💰', 'Monetary values'),
    'PERCENT': ('📊', 'Percentage values'),
    'FACILITY': ('🏛️', 'Buildings, airports, highways, bridges'),
    'GSP': ('🌐', 'Geo-socio-political entities'),
}

text = st.text_area(
    "Enter text to extract entities:",
    placeholder="Example: Apple Inc. was founded by Steve Jobs in Cupertino, California.",
    height=150,
    help="Enter text containing names, places, organizations, etc."
)

if text:
    try:
        # Tokenize, tag, and chunk
        tokens = word_tokenize(text)
        tagged = pos_tag(tokens)
        entities = ne_chunk(tagged, binary=False)
        
        # Extract entities
        entity_dict = {}
        for chunk in entities:
            if isinstance(chunk, Tree):
                entity_type = chunk.label()
                entity_text = " ".join([token for token, pos in chunk.leaves()])
                
                if entity_type not in entity_dict:
                    entity_dict[entity_type] = []
                entity_dict[entity_type].append(entity_text)
        
        if entity_dict:
            st.success(f"✅ Found {sum(len(v) for v in entity_dict.values())} entities")
            
            # Display entities by type
            st.subheader("Extracted Entities")
            
            for entity_type, entity_list in sorted(entity_dict.items()):
                emoji, description = entity_descriptions.get(entity_type, ('🔖', 'Other entity'))
                
                with st.expander(f"{emoji} {entity_type} ({len(entity_list)})", expanded=True):
                    st.caption(description)
                    
                    # Display entities as tags
                    html_tags = '<div style="margin: 10px 0;">'
                    for entity in entity_list:
                        html_tags += f'<span style="background-color: #e3f2fd; padding: 5px 12px; margin: 5px; border-radius: 15px; display: inline-block; border: 1px solid #1976d2;">{entity}</span>'
                    html_tags += '</div>'
                    st.markdown(html_tags, unsafe_allow_html=True)
            
            # Statistics
            st.divider()
            st.subheader("📊 Entity Statistics")
            
            cols = st.columns(min(len(entity_dict), 4))
            for idx, (entity_type, entity_list) in enumerate(sorted(entity_dict.items())):
                with cols[idx % len(cols)]:
                    emoji = entity_descriptions.get(entity_type, ('🔖', ''))[0]
                    st.metric(f"{emoji} {entity_type}", len(entity_list))
            
            # Highlighted text
            st.divider()
            st.subheader("Highlighted Text")
            
            highlighted_text = text
            colors = {
                'PERSON': '#ffeb3b',
                'ORGANIZATION': '#4caf50',
                'GPE': '#2196f3',
                'LOCATION': '#ff9800',
                'DATE': '#9c27b0',
                'TIME': '#e91e63',
            }
            
            for entity_type, entity_list in entity_dict.items():
                color = colors.get(entity_type, '#9e9e9e')
                for entity in set(entity_list):
                    highlighted_text = highlighted_text.replace(
                        entity,
                        f'<mark style="background-color: {color}; padding: 2px 4px; border-radius: 3px;">{entity}</mark>'
                    )
            
            st.markdown(f'<div style="line-height: 2; font-size: 16px;">{highlighted_text}</div>', 
                       unsafe_allow_html=True)
            
        else:
            st.warning("⚠️ No named entities found in the text. Try adding names, places, or organizations.")
            
    except Exception as e:
        st.error(f"Error processing text: {str(e)}")
        st.info("Make sure NLTK data is properly installed. Try restarting the app.")

st.divider()
st.caption("💡 Tip: NER works best with proper nouns and well-formed sentences.")

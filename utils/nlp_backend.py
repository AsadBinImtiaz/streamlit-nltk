"""
NLP Backend Utilities
Centralized functions for NLP processing
"""

import nltk
from typing import List, Dict, Tuple, Optional

def download_nltk_resources(resources: List[str], quiet: bool = True) -> bool:
    """
    Download required NLTK resources
    
    Args:
        resources: List of NLTK resource names
        quiet: Whether to suppress download messages
        
    Returns:
        True if all downloads successful, False otherwise
    """
    success = True
    for resource in resources:
        try:
            nltk.data.find(f'tokenizers/{resource}')
        except LookupError:
            try:
                nltk.download(resource, quiet=quiet)
            except Exception as e:
                print(f"Failed to download {resource}: {e}")
                success = False
    return success

def get_sentiment_label(compound_score: float) -> Tuple[str, str, str]:
    """
    Get sentiment label, color, and emoji based on compound score
    
    Args:
        compound_score: VADER compound score (-1 to 1)
        
    Returns:
        Tuple of (label, color, emoji)
    """
    if compound_score >= 0.05:
        return ("Positive", "green", "😊")
    elif compound_score <= -0.05:
        return ("Negative", "red", "😞")
    else:
        return ("Neutral", "gray", "😐")

def calculate_readability_metrics(text: str) -> Dict[str, float]:
    """
    Calculate various readability metrics
    
    Args:
        text: Input text
        
    Returns:
        Dictionary of readability metrics
    """
    from nltk import word_tokenize, sent_tokenize
    
    sentences = sent_tokenize(text)
    words = [word for word in word_tokenize(text) if word.isalnum()]
    
    if not words or not sentences:
        return {
            'avg_words_per_sentence': 0,
            'avg_word_length': 0,
            'lexical_diversity': 0
        }
    
    avg_words_per_sentence = len(words) / len(sentences)
    avg_word_length = sum(len(word) for word in words) / len(words)
    lexical_diversity = len(set(words)) / len(words)
    
    return {
        'avg_words_per_sentence': avg_words_per_sentence,
        'avg_word_length': avg_word_length,
        'lexical_diversity': lexical_diversity
    }

def extract_entities_from_tree(chunked_tree) -> Dict[str, List[str]]:
    """
    Extract named entities from NLTK chunked tree
    
    Args:
        chunked_tree: NLTK ne_chunk result
        
    Returns:
        Dictionary mapping entity types to lists of entity texts
    """
    from nltk.tree import Tree
    
    entities = {}
    for chunk in chunked_tree:
        if isinstance(chunk, Tree):
            entity_type = chunk.label()
            entity_text = " ".join([token for token, pos in chunk.leaves()])
            
            if entity_type not in entities:
                entities[entity_type] = []
            entities[entity_type].append(entity_text)
    
    return entities

def get_pos_tag_description(tag: str) -> str:
    """
    Get human-readable description for POS tag
    
    Args:
        tag: POS tag
        
    Returns:
        Description string
    """
    descriptions = {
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
    return descriptions.get(tag, tag)

def tokenize_and_clean(text: str, remove_stopwords: bool = False) -> List[str]:
    """
    Tokenize and clean text
    
    Args:
        text: Input text
        remove_stopwords: Whether to remove stopwords
        
    Returns:
        List of cleaned tokens
    """
    from nltk import word_tokenize
    
    tokens = word_tokenize(text.lower())
    tokens = [token for token in tokens if token.isalnum()]
    
    if remove_stopwords:
        try:
            from nltk.corpus import stopwords
            stop_words = set(stopwords.words('english'))
            tokens = [token for token in tokens if token not in stop_words]
        except:
            pass
    
    return tokens

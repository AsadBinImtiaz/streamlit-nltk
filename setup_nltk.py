"""
Setup script to download all required NLTK data
Run this once before using the application
"""

import nltk
import sys

def download_nltk_data():
    """Download all required NLTK datasets"""
    
    required_packages = [
        'vader_lexicon',      # For sentiment analysis
        'punkt',              # For tokenization
        'punkt_tab',          # For tokenization (newer versions)
        'averaged_perceptron_tagger',  # For POS tagging
        'averaged_perceptron_tagger_eng',  # For POS tagging (newer)
        'maxent_ne_chunker',  # For named entity recognition
        'maxent_ne_chunker_tab',  # For NER (newer versions)
        'words',              # Word corpus
        'stopwords',          # Stopwords for text processing
        'subjectivity',       # For subjectivity analysis
    ]
    
    print("Downloading NLTK data packages...")
    print("=" * 50)
    
    success_count = 0
    failed_packages = []
    
    for package in required_packages:
        try:
            print(f"Downloading {package}...", end=" ")
            nltk.download(package, quiet=True)
            print("✓ Success")
            success_count += 1
        except Exception as e:
            print(f"✗ Failed: {e}")
            failed_packages.append(package)
    
    print("=" * 50)
    print(f"\nDownload Summary:")
    print(f"  Successful: {success_count}/{len(required_packages)}")
    
    if failed_packages:
        print(f"  Failed: {len(failed_packages)}")
        print(f"  Failed packages: {', '.join(failed_packages)}")
        print("\nNote: Some packages may not be available for your NLTK version.")
        print("The application will attempt to download missing packages on first use.")
    else:
        print("\n✓ All packages downloaded successfully!")
        print("You can now run the application with: streamlit run home.py")
    
    return len(failed_packages) == 0

if __name__ == "__main__":
    try:
        success = download_nltk_data()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nDownload interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nError: {e}")
        sys.exit(1)

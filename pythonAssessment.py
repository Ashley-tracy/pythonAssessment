import string
from collections import Counter

def count_specific_word(text, search_word):
    """Counts the number of occurrences of a specific word."""
    if not text or not search_word:
        return 0
        
    translator = str.maketrans('', '', string.punctuation)
    clean_text = text.lower().translate(translator)
    words = clean_text.split()
    
    return words.count(search_word.lower())

def identify_most_common_word(text):
    """Identifies the most common word in the text."""
    if not text.strip():
        return None
        
    translator = str.maketrans('', '', string.punctuation)
    clean_text = text.lower().translate(translator)
    words = clean_text.split()
    
    if not words:
        return None
        
    counter = Counter(words)
    return counter.most_common(1)[0][0]

def calculate_average_word_length(text):
    """Calculates the average length of words, excluding punctuation."""
    if not text.strip():
        return 0.0
        
    translator = str.maketrans('', '', string.punctuation)
    clean_text = text.translate(translator)
    words = clean_text.split()
    
    if not words:
        return 0.0
        
    total_length = sum(len(word) for word in words)
    return total_length / len(words)

def count_paragraphs(text):
    """Counts paragraphs based on empty lines between blocks of text."""
    if not text.strip():
        return 1
        
    paragraphs = [p for p in text.split('\n\n') if p.strip()]
    
    if len(paragraphs) == 1:
        paragraphs = [p for p in text.split('\n') if p.strip()]
        
    return len(paragraphs)

def count_sentences(text):
    """Counts sentences based on punctuation (. ! ?)."""
    if not text.strip():
        return 1
        
    count = 0
    for char in text:
        if char in ('.', '!', '?'):
            count += 1
            
    return count if count > 0 else 1

if __name__ == "__main__":
    filename = "news_article.txt"
    
    # Sample text for testing
    sample_text = """The tech startup is growing rapidly! The team is developing new NLP solutions.
Is the project on track? Yes, the tech startup is doing great.

The NLP project will change the industry. We are excited about the future of NLP."""
    
    # Try to read the file, if it doesn't exist, create it with sample text
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            article_text = file.read()
    except FileNotFoundError:
        print(f"'{filename}' not found. Creating a sample file for testing...\n")
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(sample_text)
        article_text = sample_text

    print("=== TEXT ANALYSIS RESULTS ===\n")
    
    search_term = "NLP"
    print(f"1. The word '{search_term}' appears {count_specific_word(article_text, search_term)} time(s).")
    print(f"2. The most common word is: '{identify_most_common_word(article_text)}'")
    print(f"3. The average word length is: {calculate_average_word_length(article_text):.2f} characters")
    print(f"4. The text contains {count_paragraphs(article_text)} paragraph(s).")
    print(f"5. The text contains {count_sentences(article_text)} sentence(s).")
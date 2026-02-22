import re


def count_specific_word(text, search_word):
    """
    Counts the number of occurrences of search_word in text.
    Case-insensitive.
    Returns integer.
    """
    if not text or not search_word:
        return 0

    # Using regex for exact word match (case insensitive)
    pattern = r'\b' + re.escape(search_word) + r'\b'
    matches = re.findall(pattern, text, re.IGNORECASE)

    return len(matches)


def identify_most_common_word(text):
    """
    Identifies the most common word in the text.
    Returns the word as a string.
    If text is empty, returns None.
    """
    if not text.strip():
        return None

    # Extract words using regex
    words = re.findall(r'\b\w+\b', text.lower())

    word_count = {}

    # FOR LOOP (Rubric requirement)
    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    most_common = None
    highest_count = 0

    # Another FOR LOOP
    for word, count in word_count.items():
        if count > highest_count:
            highest_count = count
            most_common = word

    return most_common


def calculate_average_word_length(text):
    """
    Calculates average word length excluding punctuation.
    Returns float.
    If empty string, returns 0.
    """
    if not text.strip():
        return 0

    words = re.findall(r'\b\w+\b', text)

    total_length = 0

    # FOR LOOP (Rubric requirement)
    for word in words:
        total_length += len(word)

    if len(words) == 0:
        return 0

    return total_length / len(words)


def count_paragraphs(text):
    """
    Counts number of paragraphs.
    Paragraphs are separated by empty lines.
    Returns integer.
    If empty string, returns 1.
    """
    if not text.strip():
        return 1

    paragraphs = text.strip().split('\n\n')

    count = 0

    # WHILE LOOP (Rubric requirement)
    i = 0
    while i < len(paragraphs):
        if paragraphs[i].strip():  # IF/ELSE requirement
            count += 1
        i += 1

    return count


def count_sentences(text):
    """
    Counts number of sentences based on ., !, ?
    Returns integer.
    If empty string, returns 1.
    """
    if not text.strip():
        return 1

    sentences = re.findall(r'[.!?]+', text)

    return len(sentences)


def main():
    print("=== News Article Text Analyzer ===")

    file_path = input("Enter the path to the news article text file: ")

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            article_text = file.read()
    except FileNotFoundError:
        print("File not found. Please check the path.")
        return

    search_word = input("Enter a word to count: ")

    print("\n--- Analysis Results ---")

    print("Specific Word Count:",
          count_specific_word(article_text, search_word))

    print("Most Common Word:",
          identify_most_common_word(article_text))

    print("Average Word Length:",
          calculate_average_word_length(article_text))

    print("Number of Paragraphs:",
          count_paragraphs(article_text))

    print("Number of Sentences:",
          count_sentences(article_text))


if __name__ == "__main__":
    main()
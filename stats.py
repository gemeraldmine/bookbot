def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
    return file_contents


def get_num_words(path):
    text = get_book_text(path)
    num_words = len(text.split())
    return f"Found {num_words} total words"


def get_num_chars(path):
    lower_text = get_book_text(path).lower()
    letter_counts = {}

    for char in lower_text:
        if char.isalpha():
            char_lower = char.lower()
            if char_lower in letter_counts:
                letter_counts[char_lower] += 1
            else:
                letter_counts[char_lower] = 1
    return letter_counts

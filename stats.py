def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
    return file_contents


def get_num_words(path):
    text = get_book_text(path)
    num_words = len(text.split())
    return f"Found {num_words} total words"

def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
    return file_contents


def main():
    text = get_book_text("./books/frankenstein.txt")
    num_words = len(text.split())
    print(f"Found {num_words} total words")


main()

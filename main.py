from stats import *
import sys


def main():
    if len(sys.argv) > 1:
        path = sys.argv[1]
        word_count = get_num_words(path)
        char_count = get_num_chars(path)
        sorted_char_count = dict(sorted(char_count.items(), key=lambda item: item[1], reverse=True))


        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {path}...")
        print("----------- Word Count ----------")
        print(word_count)
        print("--------- Character Count -------")
        for key in sorted_char_count:
            value = char_count[key]
            print(f"{key}: {value}")
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

main()

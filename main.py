import sys
from stats import get_number_words, get_number_char, get_sorted_dict

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    number_words = get_number_words(book_text)
    char_count = get_number_char(book_text)
    sorted_char_count = get_sorted_dict(char_count)

    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print(" ----------- Word Count ----------")
    print(f"Found {number_words} total words")
    print("--------- Character Count -------")
    for entry in sorted_char_count:
        char = entry["char"]
        num = entry["num"]


        if not char.isalpha():
            continue
        print(f"{char}: {num}")

main()
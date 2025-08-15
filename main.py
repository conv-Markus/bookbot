from stats import get_word_count, get_char_count, sort_char_list
import sys

def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
    return file_contents

def print_report(book_path, num_words, sort_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for c in sort_list:
        if not c["char"].isalpha():
            continue
        print(f"{c["char"]}: {c["num"]}")
    print("============= END ===============")

def main():
    # book_path = "books/frankenstein.txt"
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = get_word_count(text)
    char_count = get_char_count(text)
    sort_list = sort_char_list(char_count)
    print_report(book_path,num_words,sort_list)
 

main()

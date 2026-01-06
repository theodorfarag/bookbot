import sys
from stats import get_word_count, get_letter_count, sort_letter_count
def get_book_text(filePath) -> str:
    with open(filePath) as f:
        bookText = f.read()
        
    return bookText

def print_report() -> None:
    if len(sys.argv) != 2:
        print("Missing the file path\n" \
        "Usage: python3 main.py <path_to_book>")
        exit(1)

    path = sys.argv[1]
    book = get_book_text(path)
    word_count = get_word_count(book)
    letter_count = get_letter_count(book)
    sorted_letter_count = sort_letter_count(letter_count)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}")
    print("----------- Word Count ----------")
    print(f'Found {word_count} total words')
    print("--------- Character Count -------")
    for key, val in sorted_letter_count.items() :
        if not str.isalpha(key):
            continue
        print(f"{key}: {val}")
    print("============= END ===============")

if __name__ == "__main__":
    print_report()

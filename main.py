from stats import count_words, times_each_character, sort_dictionary_by_value
import sys

def get_book_text(filepath):

    with open(filepath, 'r', encoding='utf-8') as file:
        return file.read()
def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    filepath = sys.argv[1]
    book_text = get_book_text(filepath)
    char_counts = times_each_character(book_text)
    sorted_char_counts = sort_dictionary_by_value(char_counts)
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {count_words(book_text)} total words")
    print("--------- Character Count -------")
    for item in sorted_char_counts:
        if item["character"].isalpha():
            character = item["character"]
            count = item["count"]
            print(f"{character}: {count}")
    print("============= END ===============")


if __name__ == "__main__":
    main()
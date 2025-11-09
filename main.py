import sys
from stats import number_of_words
from stats import number_of_characters
from stats import sorted_character_counts



def get_book_text(filepath):
    with open(filepath, 'r', encoding='utf-8') as file:
        return file.read()
    

    
def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
     
    print("============ BOOKBOT ============")
    print(f"Analyzing book at: {book_path}")

    text = get_book_text(book_path)

    total_words = text.split()
    print("----------- Word Count -----------")
    print(f"Found {len(total_words)} total words")

    chars = number_of_characters(text)
    sorted_chars = sorted_character_counts(chars)

    print("--------- Character Count ---------")
    for item in sorted_chars:
        print(f"{item['char']}: {item['num']}")  

    print("============= END =============")






if __name__ == "__main__":
    main()
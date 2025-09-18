import sys
from stats import get_word_count , get_character_count , get_sorted_list

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def main():
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
        book_text = get_book_text(filepath)
        num_words = get_word_count(book_text)
        chr_count = get_character_count(book_text)
        chr_list = get_sorted_list(chr_count)        
        message = f"""============ BOOKBOT ============
Analyzing book found at {filepath}...
----------- Word Count ----------
Found {num_words} total words
--------- Character Count -------"""
        print(message)
        for item in chr_list:
            if item["char"].isalpha():  # Only print alphabetic characters
                print(f'{item["char"]}: {item["num"]}')
        print("============= END ===============")
    else:
        print("Please provide a filepath to a book text file.")
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

if __name__ == "__main__":
    main()
import sys
from stats import count_words
from stats import count_chatacters
from stats import sort_characters

boot_path = ""
if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else:
    book_path = sys.argv[1]




def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

def main():
    book = get_book_text(book_path)
    word_count = count_words(book)
    characters = count_chatacters(book)
    sorted_characters = sort_characters(characters)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print (f"Found {word_count} total words")
    print("--------- Character Count -------")
    for i in range(len(sorted_characters)):
        char = sorted_characters[i]
        if char['char'].isalpha():
            print(f"{char['char']}: {char['num']}")
    print("============= END ===============")
    return word_count


main()
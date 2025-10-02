def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

def main():
    book = get_book_text("books/frankenstein.txt")
    #print(book)
    word_count = count_words(book)
    print (f"Found {word_count} total words")
    return word_count

def count_words(text):
    words = text.split()
    num_words = len(words)
    return num_words



main()
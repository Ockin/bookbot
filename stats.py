def count_words(text):
    words = text.split()
    num_words = len(words)
    return num_words


def count_chatacters(text):
    lower_text = text.lower()
    letters = {}
    for char in lower_text:
        if char in letters:
            letters[char] += 1
        else:
            letters[char] = 1
    return letters

def sort(char):
    return char["num"]


def sort_characters(char_dict):
    characters_list = []
    sorted_list = []
    for char in char_dict:
        new_dict = {"char": char, "num": char_dict[char]}
        characters_list.append(new_dict)
    characters_list.sort(reverse=True, key=sort)

    return characters_list
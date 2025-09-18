def get_word_count(text):
    words = text.split()
    return len(words)

def get_character_count(text):
    characters = list(text)
    dictionary = {}
    for char in characters:
        char = char.lower()
        if char in dictionary:
            dictionary[char] += 1
        else:
            dictionary[char] = 1
    return dictionary

# {"char": "b", "num": 4868}

def sort_on(items):
    return items["num"]

def get_sorted_list(char_dict):
    char_list = []
    for key, value in char_dict.items():
        char_list.append({"char": key, "num": value})
    char_list.sort(key=sort_on, reverse=True)
    return char_list
from collections import defaultdict

def get_number_words(book_text):
    number_words = book_text.split()
    return len(number_words)

def get_number_char(book_text):
    char_count = defaultdict(int)

    for char in book_text:
        char_count[char.lower()] += 1
    
    return char_count

def sort_on(dictionary):
    return dictionary["num"]

def get_sorted_dict(char_count):
    dictionaries = []

    for key, value in char_count.items():
        dictionary = {"char": key, "num": value}
        dictionaries.append(dictionary)

        dictionaries.sort(reverse=True, key=sort_on)
    return dictionaries
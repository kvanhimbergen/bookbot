def number_of_words(text):
    words = text.split()
    return len(words)

def number_of_characters(text):
    chars = {}
    for char in text:
        lower_char = char.lower()
        if lower_char in chars:
            chars[lower_char] += 1
        else:
            chars[lower_char] = 1
    return chars

def sorted_character_counts(char_dict):
    char_list =[]
    for ch, count in char_dict.items():
        if ch.isalpha():
            char_list.append({'char': ch, 'num': count})
   
    def sort_key(item):
        return item['num']

    char_list.sort(reverse =True, key=sort_key)
    return char_list
def count_words(text):
    words = text.split()
    return len(words)

def times_each_character(text):
    char_count = {}
    tmp = ""
    for char in text:
        tmp = char.lower()
        if tmp in char_count:
            char_count[tmp] += 1
        else:
            char_count[tmp] = 1
    return char_count

def sort_on(d):
   return d["count"]

def sort_dictionary_by_value(d):
    items = []
    for key in d:
        items.append({"character": key, "count": d[key]})
    items.sort(key=sort_on, reverse=True)
    return items
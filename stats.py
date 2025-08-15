def get_word_count(text):
    return len(text.split())

def get_char_count(text):
    new_text = text.lower()
    count = {}
    for c in new_text:
        if c in count:
            count[c] += 1
        else:
            count[c] = 1
    return count

def sort_on(items):
    return items["num"]

def sort_char_list(count):
    char_list = []
    for c in count:
        char_list.append({"char":c,"num":count[c]})
    char_list.sort(reverse=True, key=sort_on)
    return char_list
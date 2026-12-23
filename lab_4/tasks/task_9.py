import string
def word_frequency(text):
    result = {}
    if isinstance(text, str):

        for _ in string.punctuation:
            text = text.replace(_, ' ')
        words = text.lower().split()
        for word in set(words):
            result[word] = words.count(word)

    return result

print(word_frequency('.ad.,ad...ds.,..ad'))
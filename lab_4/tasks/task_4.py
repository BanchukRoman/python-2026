def is_pangram(word):
    if not isinstance(word, str) or not word:
        return False
    alphabet = 'qwertyuiopasdfghjklzxcvbnm'
    for letter in set(word.lower()):
        if letter in alphabet:
            alphabet = alphabet.replace(letter, '')
        if alphabet == '':
            return True
    return False

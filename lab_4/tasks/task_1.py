def count_vowels(string):
    vowels = 'aeiouAEIOU'
    count = 0
    if string:
        for char in string:
            if char in vowels:
                count += 1
    return count


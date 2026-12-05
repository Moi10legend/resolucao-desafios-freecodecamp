def get_frequency(s):
    characters_repetition = {}
    for character in s:
        if character in characters_repetition:
            characters_repetition[character] += 1
        else:
            characters_repetition[character] = 1
    return characters_repetition

print(get_frequency("test"))
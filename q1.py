def count(sentence):
    if sentence  == "":
        return 0
    vowels = "aeiouAEIOU"
    if sentence [0] in vowels:
        return 1 + count(sentence[1:])
    return count(sentence[1:])

word=count("I love python")
print(word)

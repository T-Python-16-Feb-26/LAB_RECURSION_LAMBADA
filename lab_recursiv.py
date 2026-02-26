def count_vowels(text):
    vowels = "aeiou"

    # base case
    if text == "":
        return 0

    if text[0].lower() in vowels:
        return 1 + count_vowels(text[1:])
    else:
        return count_vowels(text[1:])


# input from user
phrase = input("enter a word or phrase: ")
result = count_vowels(phrase)

print("number of vowels:", result)

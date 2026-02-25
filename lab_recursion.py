# -------- Question 1: Recursion --------

def count_vowels(text):
    if text == "":
        return 0

    vowels = "aeiouAEIOU"

    first_letter = text[0]
    rest = text[1:]

    if first_letter in vowels:
        return 1 + count_vowels(rest)
    else:
        return count_vowels(rest)


phrase = "I love python"
print(count_vowels(phrase))


# ---- Question 2----

numbers = [40, 35, 10, 15, 20]

squared_list = list(map(lambda x: x * x, numbers))

print(squared_list)

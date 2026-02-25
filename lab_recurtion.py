def vowels_in_word(word:str):
    vowels=["a","e","o", "i","u"]
    if len(word)==0:
        return 0
    if word[0].lower() in vowels:
       return 1 +vowels_in_word(word[1:])
    else:
        return vowels_in_word(word[1:])

input_user=input("Enter text: ")

print(vowels_in_word(input_user))
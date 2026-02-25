def check_vowels(sentence):
    if sentence == "":
        return 0
    
    vowels = "aeiouAEIOU"
    
    if sentence[0] in vowels:
        return 1 + check_vowels(sentence[1:])
    else:
        return check_vowels(sentence[1:])

phrase = "I love python"
print(check_vowels(phrase))   
  
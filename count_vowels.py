def count_vowels(phrase):
    vowels = "AEIOUaeiou"


    if phrase == "":
        return 0

    
    if phrase[0] in vowels:
        current_count = 1
    else:
        current_count = 0


    return current_count + count_vowels(phrase[1:])
sentence="I love python"

print(f"The number of vowels in ({sentence}) is {count_vowels(sentence)}") 

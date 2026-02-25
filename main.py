def count_vowels(word):
    if len(word)==0:
        return 0
    char =word[0].lower()
    vowels ="aeiou"

    if char in vowels:
        return 1+count_vowels(word[1:])
    else:
        return count_vowels(word[1:])
print(count_vowels("HELLO AI World"))

numbers = [12,15,23,55,10]
squared_list=list(map(lambda x: x*x,numbers))
print(squared_list)
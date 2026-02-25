#Q1

def phrase_vowels(text, index=0):
    if index == len(text):
        return 0
    
    count = 1 if text[index] in "aeiouAEIOU" else 0
    
    return count + phrase_vowels(text, index + 1)


print(phrase_vowels("I love A python"))


#_____________________________________#

#Q2:

List_of_num =[40,35, 10, 15, 20]
square = list(map(lambda num: num ** 2, List_of_num))
print(square)

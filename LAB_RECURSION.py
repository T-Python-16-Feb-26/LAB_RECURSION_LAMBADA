'''Using recursion, if given a word/phrase return how many vowels(a,e,i,o,u) are in that phrase or word:

#### Note: the function should be able to count how many vowels no matter if it is lowercase or uppercase . 
#### Example: given the phrase `I love python` , it should return : `4` '''

def extract_vowels(word):
    if not word:
        return ''
    vowels='aeouiAEOUI'
    if word[0] in vowels:
        return word[0]+ extract_vowels(word[1:])
    else :
        return extract_vowels(word[1:])
    
word = 'i love python'
result = extract_vowels(word)
print (f'in sentenc: {word}:\n is: {result}')
    
    


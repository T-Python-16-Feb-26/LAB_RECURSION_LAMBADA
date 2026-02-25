def vowels_couning(phrase:str, count:int = 0):
    '''
    this function takes a phrase and count the number of vowels in that phrase
    '''

    if phrase == "":
        return count
    
    if phrase[0].lower() in "aeiou":
        count = count + 1
    
    return vowels_couning(phrase[1:], count)  
    

user_input = input("please inter a phrase: ")
print(vowels_couning(user_input))
 
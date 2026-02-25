def count_vowels(user_input ,i,count):
    
    if i == len(user_input):
        print("print some")
        return count
    
    elif user_input[i] == "a" or user_input[i] == "e" or user_input[i] == "i" or user_input[i] == "o" or user_input[i] == "u":
        
        return count_vowels(user_input,i+1, count+1)
    
    elif user_input[i] == "A" or user_input[i] == "E" or user_input[i] == "I" or user_input[i] == "O" or user_input[i] == "U":

        return count_vowels(user_input,i+1, count+1)
    
    return count_vowels(user_input,i+1,count)

i = 0
count = 0
user_input = input("please enter your word or sentence: ")
result = count_vowels(user_input,i,count)
print(f"Vowles: {result}")
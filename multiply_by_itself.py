
num_list=[40,35,10,15,20]


# 1st way
lambda_func=lambda num:num*num

print(list(map(lambda_func,num_list)))

#2nd Way (Directly)

print(list(map(lambda num:num*num,num_list)))

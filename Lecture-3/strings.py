name = "alex"
gender = 'male'

# Hi, I am "Nemo"

# print("Hi, I am "Nemo"") wrong way 
# print('Hi, I am "Nemo"')correct way 

# Hi, I am 'Nemo'

# print('Hi, I am 'Nemo'') wrong way of doing it 
# print("Hi, I am 'Nemo'")

# print("Hi, I am \"Nemo\"")


# indexing -> position of a character in a string from left to right 
# p  y  t  h  o  n 
# 0  1  2  3  4  5 <- positive index (how many to skip to reach the character)
# -6 -5 -4 -3 -2 -1 <- negative (it tells position of the character from last)
# anything >5 is invalid index 

value = "python"
# print(value[4])
# print(value[-2])

# string slicing [start:end:step]
# default values 
# step = 1 (optional)
# start = 0 (optional)
# end = length of the string (optional)
# print(value[2:6])
# print(value[0:6:2])

# print(value[2:])
# print(value[:4])
# print(value[:])

# print(value[::-1])

print(len(value))
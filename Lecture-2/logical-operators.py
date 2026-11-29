"""
c1 and c2 are comparision 

ex: c1 and c2 
- True -> when both c1 and c2 are Ture 
- False 

ex: 5 < 4 and 5 > 6 -> False 


ex: c1 or c2 
- True -> when any one of them is true 
- False 

ex: 1%2 == 0 or 1%3 == 0 -> False 
- it is to check if a number is divisible by 2 or 3 

ex: not 1% 2 == 0: # numbers that are not divisible by 2 
- True 
"""

start = 1 
end = 10 
number = 6

# print(number >= start and number <= end)

print(number % 2 == 0 or number %3 == 0)
"""
1- Heads
0- Tails 
"""
import random 

HEADS = 1 
TAILS = 0 

result = random.randint(0,1)

if result == HEADS: 
    print("Heads")
else: 
    print("Tails")
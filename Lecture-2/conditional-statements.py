"""
if <- condition 
elif <- condition 
else <- no condition needed 
match <- in later session 

elif is dependent on if without if you cannot write elif 
1 if can have N number of elif 

else is also dependent on if without if you cannot write else 
1 if can only have 1 else 

if -> elif -> else (if else ladder)
if -> else -> elif X valid 
"""

light = "pink"

# sequential if's -> is not a good idea to use when the conditions are mutually exclusive 
# if light == "red":
#     print("stop")
# if light == "yellow": 
#     print("wait")
# if light == "green": 
#     print("go")

if light == "red": 
    print("stop")
elif light == "yellow": 
    print("wait")
elif light == "green": 
    print("go")
else: # when none of the above are true 
    print("Invalid color")
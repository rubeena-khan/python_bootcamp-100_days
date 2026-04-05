# randomization and list

import random
friends = ["hemme", "rina","varsha", "maria", "kaya"]
print(random.choice(friends))       # picking random name from list

# 2 option we can get random num from range
# random.index= random.randint(0,len(friends)-1)
random_index= random.randint(0,4)
print(friends[random_index])

num_of_friends = len(friends)
print(friends[num_of_friends-1])              # last item of list

# NESTED LIST
# index 0 to n-1 hota hai , len is equal to total num of items n hota hai
# a list has 30 items then it index ranges from 0 to 29  , or index[30] gives index out of range error
# and its len() gives you 30

fruits = ["apple", "banana", "cherry"]
vegetables = ["apple", "banana", "cherry"]
dirty_dozen=[fruits, vegetables]
print(dirty_dozen)
print(dirty_dozen[1][2])
# list inside list will be also index as 0 1 2 ....so [0] -index of sublist , [1] - means index of item from that sublist




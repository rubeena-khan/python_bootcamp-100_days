# primitive data types
# string
# integer
#float
# boolean

# 1) string
#  in memory save as array and applied all rules of array to function like index from 0 1 2 3 ...... -1
# we can access the char in string by [index]
# subscripting

print("hello world"[1])
# it will only print e from hello world
print("hello world"[-1])
#[-1] is last character of string then -2 then -3 from right to left

msg="hello world"
print(msg[2:5])
# this will give you slice of string

#output

# e
# d
# llo

# use of len() to find the length of string
#we can take input from user
my_name = input("what is your name?")
print(my_name)
print(len(my_name))
print(my_name[-3])

#output
# rubeena khan
# 13
# a

#or we can take is as hard coded value
name_mine = "rubeena"

print(name_mine)
print(type(name_mine))
print(len(name_mine))

#output
# rubeena
# <class 'str'>
# 7

# numbers as string will be concatenated
print("123" + "234")

#output
# 123234

#--------------------------------------------------------------------------------
# 2) Integer
# integer will directly used as integer to do calculation
print(123+345)
num=123
print(type(num))
# number separated by _ will consider as full number replacing _
print(123_233_455_455)

#output
# 468
# 123233455455
#<class 'int'>

# 3 ) float
print(3.14)
num2=12.3
print(type(num2))

# output
#3.14
#<class 'float'>

# 4 ) boolean
# True False
print(True)
print(False)
bool_1=True
print(type(bool_1))

#output

# True
# False
# <class 'bool'>



#print statement
print("Hello World")
# input statement for taking input from user and saving into variable

#----------------------------
# to write different type of data type in print statement in print fun we use f statement
# example
score=0
hight=1.20
is_winnig=True
print(f"your score is: {score}, your hight is : {hight}, your winning ststus is :  {is_winnig}")

#output
#your score is: 0, your hight is : 1.2, your winning ststus is :  True

name = input("what is your name? \n ")
name_type = type(name)
print(name_type)

# to know the number of char in input string ut we cannot find length of number
length_name = len(name)
print(length_name)

#simple input will give you the string as input but if you have to convert it into other datatype
age = int(input("what is your age?\n "))
age_type = type(age)
print(age_type)

# variable name rules
# * descriptive , no space , use (_) for space , no start with num or special character , no special character as variable name



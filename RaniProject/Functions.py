# functions are some functionalities from python we can directly use in our program
#### NOTE : each function take a specific type of datatype as an argument
# len() to calculate the length of string
print(len("hello"))
# anything in "" will consider as string
print(len("hello111"))
# len() give number of character in integer if you want to take this in any print statement then convert it in string
#output
# 5
# 8

# len() doesnt give length of integer : it gives type error because ...it only take string
# ## Type() to find out the data type of data in a variable  *** TYPE CHECKING ***
print(type("Ruby"))
print(type(113))
print(type(1.23))
print(type(True))

#output
# <class 'str'>
# <class 'int'>
# <class 'float'>
# <class 'bool'>

#-----------------------------------------------------------------------------------#
# TYPE CONVERSION
# converting one datatype into other

# int() , float() , str(), boll() ---this are the functions we can use to conver one data type to other

print("123")
print(type(123))

print("123" + "234")
# this will concatenate the two numbers written as string and give 123234
print(int("123") + int("123"))
# it will conver number written as string into actual integer and then do sum and then give answer 246

#--------------------------------------------------------------------------------
# find number of letters in your full name with space
user_name=input("what is your full name? \n")
print(user_name)
print(type(user_name))
print(len(user_name))
print("Number of letters in your name: " + str(len(user_name)))
# here just to print length of string variable -- user_name in print statement we needed to convert it into string

# converting always integer into string just to print is not good practice so we ecan use f string and encode varible name in {----}
num_length = len(user_name)
print(f"Number of letters in your name:  {num_length}")

#output
# rubeena khan
# <class 'str'>
# 13
#Number of letters in your name: 13


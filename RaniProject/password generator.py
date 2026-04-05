# password generator project
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z','A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y','Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols=['!','#','$','%','^','&','*','(',')','+']

print("welcome to the password generator")
nr_letters = int(input("how many letters would you like in your password ? \n"))
nr_symbols = int(input("how many symbols would you like in your password ? \n"))
nr_numbers = int(input("how many numbers would you like in your password ? \n"))

# easy version
# password = ""
# for char in range(0,nr_letters):
#     password += random.choice(letters)
# for char in range(0,nr_symbols):
#     password += random.choice(symbols)
# for char in range(0,nr_numbers):
#     password += random.choice(numbers)
# print(password)

# string cannot shuffle ha ha ha ...
# we need to create list name password and then we can shuffle password

password_list=[]
for char in range(0,nr_letters):
    password_list += random.choice(letters)      # or we can use .append
for char in range(0,nr_symbols):
    password_list += random.choice(symbols)
for char in range(0,nr_numbers):
    password_list += random.choice(numbers)
print(password_list)

# how to change the order of items in the list python
random.shuffle(password_list)
print(password_list)

# how can we convert list into string - use for loop
password=""
for char in password_list:
    password+=char
print(f"Your password is {password}")

# how can we build a password generator which is used by all authentication API
# how can we set rules for password 


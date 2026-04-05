#passwords generator strong password
# for loop

# for item in list_of_items:                    @ syntax
#    do this

#---------------------------------------------------------------#
# fruits = ["apple", "banana", "cherry"]
# for fruit in fruits:
#     print(fruit)
#     print(fruit + " "+ "pie")

# WHATEVER  you have written in indentation of for loop then it will run as many times as for loop will run
# program to find the highest score

student_score=[120,130,251,213,251,231,124,321,245,212]
# total_score=sum(student_score)
# print(total_score)

# manually sum
sum = 0
for score in student_score:
    sum+= score
print(sum)

#----------------------------------------------#
# max number
print(max(student_score))
print(min(student_score))

# manually
max_score=0
for score in student_score:
    if score > max_score:
        max_score = score
print(max_score)

# output
# 2098
# 321
# 120
# 321

#----------------------------------------------------------------------#
# RANGE fun - this fun has to be used with conjunction with other fun ---for loop
# for number in range(a,b):                # not include b
 #   print(number)

for number in range(1,11):
     print(number)
# it will print number from 1 to 10 not 11
# we can give step size , jump of number in given range

for number in range(1,21,3):
     print(number)
# it will give number 1 ,4 ,7,....19

# add number from 1 to 100
# sum_of_digits = 0
# for number in range(1,101):
#     sum_of_digits += number
# print(sum_of_digits)
#
# a=int(input("enter the first number in range "))
# b=int(input("enter the last number in range "))
#
# sum_of_digits = 0
# for number in range(a,b+1):
#     sum_of_digits += number
# print(sum_of_digits)

# or we just need to take range from user and print in steps given
aa=int(input("enter the first number in range "))
bb=int(input("enter the last number in range "))
cc=int(input("enter the steps you need in range  "))
for number in range(aa,bb,cc):
     print(number)


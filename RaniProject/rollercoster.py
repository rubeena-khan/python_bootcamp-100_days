# criteria of a person sitting in rollercoster
# if else statement

# print("welcome to the Rollercoster")
# height = int(input("what is your height in cm : "))
#
# if height>=120:
#     print("you can ride the rollercoster ")
# else:
#     print("sorry you have to grow taller before you can ride ")

#--------------------------------------------#
# # check for age also
# print("welcome to the RollerCoster")
# height = int(input("what is your height in cm : "))
#
# if height>=120:
#     print("you can ride the RollerCoster ")
#     age = int(input("what is your age : ?"))
#     if age<=12:
#         print("please pay $5.")
#     elif age<=18:
#         print("please pay $7.")
#     else:
#         print("please pay $12.")
#
# else:
#     print("sorry you hav eto grow taller before you can ride ")

# we are first testing height, if its 120 cm or above then you can go to ride
# if your height is above 120 cm then you need to tell age if its below 12 the pay 5$ , below 18 7$ , above that 12 $
#----------------------------------------------------------------------------#

# now complexity of program is increased if

print("welcome to the RollerCoster")
height = int(input("what is your height in cm : "))
bill=0
if height>=120:
    print("you can ride the RollerCoster ")
    age = int(input("what is your age : ?"))
    if age<=12:
        bill=5
        print("child tickets are $5.")
    elif age<=18:
        bill=7
        print("youth tickets are $7.")

    elif age>=45 and age>=55:    #45<= age <=55
        print("everything is going to be ok . have a free ride on us !")
    else:
        bill=12
        print("adults tickets are $12.")



    wants_photos = input("Would you like to have a photo? (y/n) : ")
    if wants_photos=="y":
        bill+=3

    print(f"your final bill is :{bill}")
else:
    print("sorry you hav eto grow taller before you can ride ")

# pizza delivery program
# small pizza (S)= $15
# medium pizza (M) = $ 20
# large pizza (L)= $25
# add pepperoni for small pizza (y or n) = +$2
# add pepperoni to medium or large pizza (y or n) =+$ 3
# add extra cheese for any pizza (y or n )= +$ 1

print("Welcome to python Pizza Deliveries !!!")
size=input("what size of pizza do you want? S,M,L \n")
pepperoni=input("Do you like pepperoni on your pizza ? y or N ")
extra_cheese= input("Do you like extra cheese ? y or N ")

bill=0
# todo: work out how much they need to pay based on their pizza size choice .
if size=="S":
    bill+=15
elif size=="M":
    bill+=20
elif size=="L":
    bill+=25
else:
    print("you have typed something wrong ")

# todo: work out how much to add to their bill based on their pepperoni choice .

if pepperoni == "y":
   if size=="S":
       bill+=2
   else:
       bill+=3

# todo: work out their final amount based on whether if they want extra cheese.

if extra_cheese=="y":
    bill+=1

print(f"your final bill is ${bill}.")

# there is an exception in code if user typed anything other that s m L still code is running , it should not work it should give else statement







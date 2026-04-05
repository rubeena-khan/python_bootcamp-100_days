# creating tip calculator when we go to some hotel, we need to split the bills and add the tip then we can use it
print("Welcome to the tip calculator")
bill= float(input("what was your total  bill: "))
tip= int(input("what percentage of tip would you like to give : "))
people=int(input("how many people to split the bill: "))

# to calculate the tip :    (bill*tip)/100  #  to get tip percentage
tip_in_percentage=tip/100*bill
print(f"total tip calculated :{tip_in_percentage:.2f}")

# bill was already given by user so now bill + tip percentage = total money to pay
bill_with_tip=bill+tip_in_percentage
print(f"Total money to pay  : {bill_with_tip}")

# now we have given how many people will be splitting the bill
each_person_pay=bill_with_tip/people
print(f"Each person should pay: ${each_person_pay:.2f}")

print("Thank you for visiting our Restaurant Hope you have enjoyed the meal today ")

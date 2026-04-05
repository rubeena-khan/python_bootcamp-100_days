# BMI CALCULATOR
# round function to round up the float number


height = float(input("Enter your height in cm : "))
weight = int(input("Enter your weight: "))
bmi = weight / (height * height)    # bmi calculation farmula
bmi = round(bmi, 2)                 # bmi will be in float and we need to precise it into two prcision point
print(bmi)
print(f"your bMI is :{bmi}")

# Variables definition
integers = 2  #whole numbers   
floats = 4.5  #decimal numbers
strings = "I_Am_Favoured"  #they are inside quotes 
print("the variables", integers, floats, strings)

# Print{}
# Int()
# float()
# str()
# bool()
age = int(input("enter your age: "))
print(f"You will be {age + 1} years old next year.")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
sum_result = num1 + num2
print(f"The sum of {num1} and {num2} is {sum_result}.")

#USSD Code
code1 = int(input("Enter what 1 stands for: "))   #stands for check balance
code2 = input("Enter code2: ")       #stands for transfer
code3 = float(input("first balance: "))   #account balance
print("Welcome to GT Bank", code1, code2, code3)


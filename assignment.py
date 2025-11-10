num1=int(input("Enter your first number:"))
num2=int(input("Enter your second number:"))
num3=int(input("Enter your third number:"))

if num1>num2 and num1>num3:
    print(f"{num1} is greater than {num2}")
    print(f"{num1} is greater than {num3}")

elif num2>num1 and num2>num3:
    print(f"{num2} is greater than {num1}")
    print(f"{num2} is greater than {num3}")

else:
    print(f"{num3} is greater than {num1}")
    print(f"{num3} is greater than {num2}")


#logical operator
print(num1==num2)
print(num1>num2)
print(num2>num1)
print(num3>num1)
print(num3>num2)
print(num1<num2)
print(num2<num1)
print(num3<num2)
print(num1<=num2)
print(num2<=num1)
print(num3<=num2)

def stephen():
    print("My name is Stephen")
stephen()

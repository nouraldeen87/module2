#!/usr/bin/python3
first_number=int(input("Enter the first number:"))
second_number=int(input("Enter the second number:"))
total= first_number * second_number

if total>0:
    print(f"{first_number} x {second_number} = {total}")
    print("The result is positive.")

elif total<0:
    print(f"{first_number} x {second_number} = {total}")
    print("The result is negative.")

else:
    print(f"{first_number} x {second_number} = {total}")
    print("The result is positive and negative.")

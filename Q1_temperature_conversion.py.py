# Assignment 4 section B;temperature_converter_py:
def celsius_to_fahrenheit(c):
     """ convert temperature from degree celsius to fahrenheit:
     F=(C*9/5)+32)"""
     fahrenheit=(c*9/5)+32
     return fahrenheit 
celsius_to_fahrenheit(100)
print(f"{celsius_to_fahrenheit(100)}F")
print(f"{celsius_to_fahrenheit(85)}F")

#question 1b
def fahrenheit_to_celsius(F):
     """convert temperature from degree fahrenheit to celsius=(F-32)*5/9):"""
     celsius=(F-32)*5/9
     return celsius
fahrenheit_to_celsius
print(f"{fahrenheit_to_celsius(32)}c")
print(f"{fahrenheit_to_celsius(212)}c")
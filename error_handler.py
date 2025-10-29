# '''retirement_age_calculator'''
# worker_age=input("enter workers age:").strip()
# if worker_age.isdigit():
#     age=int(worker_age)
#     retirement_age=age+35
#     print (retirement_age)
# else:
#     print("write age in figure")   #error handling with if/else statement
# """ZeroDivisionError"""
# try:
#     value=int(input("enter a number:"))
#     result=100/value
#     print(result)

# except:#except ZeroDivisionError
#     print("invalid number") 

#     #"""using except statement to handle different error"""
# try:#except ZeroDivisionError:
#     print("you cannot divide by 0")
# finally:
#     print("smile😂")

#     """Retirement age calculator"""
# try:
#     worker_age=input("enter worker's age:").strip()
#     if not worker_age.isdigit():
#         raise ValueError("enter age in figure")
#     age=int(worker_age)
#     if not 18<=worker_age<=25:
#         raise ValueError("worker's age must be between 18 and 25")
# except ValueError as e:    # as e means nickname for ValueError
#     print(f"enter correct information:{e}")   #catching all the errors
# else:
#     retirement_age=age+35
#     print(f"you will retire at age{retirement_age}years old.")


# """ Open user form"""
# try:
#     f=open("data.text","r")
#     content=f.read()
# except FileNotFoundError:
#     print("file not found.")
# finally:
#     print("closing file...")
class ZeroError(Exception):
 """collection of even_numbers"""
even_number=[]
try:
   even_number=input("enter numbers")
   if not even_number.isdigit():
        raise ValueError("enter even_number in figure")
   numbers =int(even_number)
   if numbers<2:
        raise ValueError ("number greater than 2")
except ValueError as e:
   print(f"numbers you entered are not digits or not > 2{e}")
else:
   if numbers % 2==0:
        even_number.append(numbers)
        print(f"even_number collected are:{even_number}")
   else:
    print(f"the number is odd")
    counter=+1
finally:
    print("sorry we met a dead end")
    print("thank you")







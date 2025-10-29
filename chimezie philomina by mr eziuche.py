# code of 2 numbers ("A" and "B") ascertain the difference:
A=float(input("enter the first number(A): "))
B=float(input("enter the second number(B): "))
if A>B:
    result =A-B
    print(f"A-B={result}")
elif B>A:
    result=B-A
    print(f"B-A={result}")
else:
    print("A==B")

# code of string of any length based on character index(without using lists):
text=input("enter any text:")
text=text.replace("","")
clean_text=""
for char in text:
    if char.isalpha():
        clean_text+=char
result=""
for i in range(len(clean_text)):
    if i % 2==0:
     result+=clean_text[i].upper()
else:
   result+=clean_text[i].lower()
   print("resulting string:",result)

# code of application form:
name=input("enter your name:")
gender=input("enter your gender(male/female):").lower()
age=int(input("enter your age:"))
if age<18:
    print(f"sorry,{name},you are not eligible for the job(under18).")
elif age>50:
    print(f"sorry,{name},you are above eligible age limit(over 50).")
else:
    if gender=="male":
        if age<25:
            department=" customer care development"
        elif age<45:
             department="engineering"
        else:
             department="security"
    else:
        if age<31:
            department="customer care development"
        else:
            department="admin"
    print(f"congratulations{name}!you have been placed in {department}department.")

# Q1 Write a python program to add tow number
# a=int(input("Enter the Value of a: "))
# b=int(input("Enter the Value of b: "))
# print("The sum of a & b is = ",a+b)

# Use a comparegion to find whether a given varibale a is grater than b or not 
# print("a is grater than b :",a>b) 

# Write a python program to find the remaider of a diveded by 2
# print("The remainder of a/2 is :",a%2)

# making a gmail validation 
gmail=input("Enter E-mail ID")
# mail="faisal@gamil.com"
# print(gmail[-10:])
if gmail[-10:]=="@gmail.com":
    print("your E-mail Id is: ",gmail)
else:
    print("Invalid E-mail Id")
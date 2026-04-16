print("My first file")
#Hi How are you?
#script set of instructions
#progrsm is complete solution that work on its own
#variable and constants
# a = 100
# a = hello
#a = 25
#b = 23
#z = a/b
#+,*,/,- arithmetic operator
#int,fload,boolean, str data types
#casting type(a) , int(a), str(b)
#print(f"when we divide {a} by {b} then we get {z}")
#conditional if condition :
# if condition :
#    code
#else :
#    code

#for loop
#for i in range(1,11):
#   print (f"{i}")
#while loop
#while condition:
#   code
#   break
#get ENV from user and prin it
#== != > < >= <=
ENV = input("Hello User, Kindly Enter the ENVIRONMENT you want to login(DEV/STAGE/PROD): \n")
print(f"{ENV}")
if ENV == "PROD":
    print(f"Don't deploy on Friday")
elif ENV == "STAGE" :
    print(f"Take the backup and test")
else :
    print(f"Deploy at any time")


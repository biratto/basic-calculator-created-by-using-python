

def add(a,b):
 return a+b
def subtract(a,b):
 return a-b
def multiply(a,b):
 return a*b
def division(a,b):
 return a/b


 


print("1 - Add ")
print("2 - Subtract")
print("3 - Multiply ")
print("4 - Division")
print("5 - Exit")


while True:


 Options = int(input("1,2,3,4 or 5 to Exit "))

 if Options not in (1,2,3,4,5):
  print("Please enter a valid value ")
  continue
 a=int(input("Enter first number please "))
 b=int(input("Enter second number please "))
 
  


 if Options == 1 :
  
  print(add(a,b))
 
 elif Options == 2 :
  print(subtract(a,b))

 elif Options == 3 :
  print(multiply(a,b))

 elif Options == 4:
   if b== 0: 
    print("Invalid value")
   else:
    print(division(a,b)) 
 elif Options == 5:
  break 
 
  
  
 
 

 
 
  


               


# Implement Python Switch Case Statement using Class
class Switch:

   # constructor
   def switch(self, symbol, num1, num2):

       # creating a default statement
       def default():
           print("Please enter valid value")

       # using getattr method
       return getattr(self, str(symbol), lambda: default())(num1, num2)

   # case 1
   def add(self, num1, num2):

       # print sum
       print(num1+num2)

   # case 2
   def subtract(self, num1, num2):

       # print subtraction
       print(num1-num2)

   # case 3
   def multiply(self, num1, num2):

       # print multiplication
       print(num1*num2)

   # case 4
   def divide(self, num1, num2):

       # print division
       print(num1/num2)

# creating object
switchObject = Switch()

# calling the created object
switchObject.switch("add", 2, 4)
switchObject.switch("divide", 9, 3)
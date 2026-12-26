# creating a function for switch statement
def switch(case):
   number1 = 8
   number2 = 4

   # checks if the argument matches first case
   if case == "+":

       # prints the sum of two numbers
       print("sum is {}".format(number1+number2))

   # checks if the argument matches second case
   elif case == "-":

       # prints the subtraction of two numbers
       print("Subtraction is {}".format(number1-number2))

   # checks if the argument matches third case
   elif case == "/":

       # prints the division of two numbers
       print("division is {}".format(number1/number2))

   # checks if the argument matches fourth case
   elif case == "*":

       # prints the product of two numbers
       print("product is {}".format(number1*number2))

   # else statement
   else:

       # print the invalidation
       print("Please provide valid symbol!")

# calling function
switch("+")
switch("/")

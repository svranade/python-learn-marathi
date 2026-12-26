import time
import functools
import operator
import random
import math

print('अंकगणित परीक्षा - गुणाकार ')
time.sleep(2)
print('कमीतकमी वेळेत खालील गुणाकार करा ')
time.sleep(3)
print('सुरुवात करा')
end_time = 30
start_time = time.time()

score = 1
correct=0
# Game Logic
numbers_list = []
while True:  
    value1 = random.randint(1,9)
    value2 = random.randint(1,9)
    answer = value1*value2
    print(' प्रश्न - ',score,' -  ', value1,' X ',value2, ' ?')

    guess = int(input())

    if guess == answer:
        print(' बरोबर ')
        correct=correct +1
        score = score + 1
        continue

    else:
        print('चूक. उत्तर = ', answer)
    

        if(elapsed_time > end_time):  
                break  

        
  
print('एकूण प्रश्न  = ', score,' बरोबर उत्तरे = ', correct , ' लागलेला वेळ = ', elapsed_time, ' सेकंद ')

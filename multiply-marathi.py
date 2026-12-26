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
start_time = time.time()

score = 0
correct=0
# Game Logic

while True:
    difficulty_setting = 2
    difficulty_progression = math.floor(score/10)
    overall_difficulty = difficulty_setting + difficulty_progression

    numbers_list = []
    for x in range(overall_difficulty):
        value = random.randint(1,9)
        numbers_list.append(value)

    answer = functools.reduce(operator.mul, numbers_list, 1)
    print(' प्रश्न - ',score,' -  ', numbers_list)

    guess = int(input())

    if guess == answer:
        print(' बरोबर ')
        correct=correct +1
        score = score + (1 * overall_difficulty)
        
        continue

    else:
        print('चूक. उत्तर = ', answer)
    

        elapsed_time = time.time() - start_time
        
        break
print('एकूण प्रश्न  = ', score,' बरोबर उत्तरे = ', correct , ' लागलेला वेळ = ', elapsed_time, ' सेकंद ')
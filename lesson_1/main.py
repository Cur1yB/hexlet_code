## Algoritmic
'''print('Hello')
print('World')
print('Next')
print('Step')'''

## Variables
letters = 'abcd'

'''
В классе учится 20 студентов. В колледже 15 кабинетов на этаже. Всего в колледже 3 этажа.
Сколько максимально поместится студентов в колледже?
'''
# Constants

STUDENTS_CAPACITY = 20
FLOORS_COUNT = 3 
FLOOR_CLASSROOM_COUNT = 15

students = STUDENTS_CAPACITY * FLOORS_COUNT * FLOOR_CLASSROOM_COUNT

# print(f'In college {students} students')

# Data Types

name: str = 'JOOOOOhn'
age: int = 25
is_man: bool = True
salary: float = 1000.50
number: complex = 1 + 2j

# str

"""print(
    'привет'.upper(),
    'привет'.lower(),
    'привет мир'.capitalize(),
    'привет мир'.title(),
    'hello'.index('l'),
    '   hello    '.strip(),
    sep='\n'
)

print('abcdefghijklmnop')"""

name = 'A'

# int and arithmetic

'''print(
    10 + 20, # 3
    10 - 20, # 3
    10 * 20, # 2
    10 / 20, # 2
    55 // 20, # 2
    55 % 20, # 2
    3**3, # 1
    sep='\n'
)'''

'Напишите программу, которая выводит на экран либо "Четное", либо "Нечетное"'

"""is_even: bool = False
if is_even:
    print('Четное')
else:
    print('Нечетное')
"""

# float

number = 6 / 2

print(number, type(number))
from math import floor, ceil
print(ceil(5.99999999999))

## collections

# list

peoples = [
    'John',
    'Bob',
    'Vasya',
    'Ivan'
]


peoples[0] = 'Johny'
peoples.append('Vasya')
vasya_number = peoples.index('Vasya')
peoples.insert(0, 'Ivan')
while 'Ivan' in peoples:
    peoples.remove('Ivan')
# print(peoples)

## stack FIFO
stack = ['task1', 'task2', 'task3']

import time

while False:
    task_for_execution = stack.pop()
    print(f'Выполняю задачу {task_for_execution}')
    last_number = task_for_execution[-1]
    new_number = int(last_number) + 1
    new_task = 'task' + str(new_number)
    stack.insert(0, new_task),
    time.sleep(0.2)

## stack LIFO

while False:
    task_for_execution = stack.pop()
    print(f'Выполняю задачу {task_for_execution}')
    last_number = task_for_execution[-1]
    new_number = int(last_number) + 1
    new_task = 'task' + str(new_number)
    stack.append(new_task),
    time.sleep(0.2)

list_orig = [1, 2, 3]
list_copy = list_orig.copy()
list_copy.append(4)

from copy import copy, deepcopy

# print(list_orig, list_copy)

matrix_orig = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
from json import dumps

# copy_matrix = matrix_orig.copy()
copy_matrix = deepcopy(matrix_orig)
copy_matrix.append([10, 11, 12])

def print_matrix(matrix):
    print('[')
    for row in matrix:
        print('  ' + str(row))
    print(']')

copy_matrix[2][1] = 100

# print_matrix(copy_matrix)
# print_matrix(matrix_orig)
matrix_orig.extend([
    [10, 11, 12],
    [13, 14, 15]
])
print_matrix(matrix_orig)

# tuple

numbers = (1, 2, 3, 4)
result_numbers = []
# Raise error if you want to change tuple
for number in numbers:
    if number != 2:
        result_numbers.append(number)
result_numbers = tuple(result_numbers)
print(result_numbers)
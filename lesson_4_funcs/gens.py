from time import time

def my_gen():
    for i in range(10):
        yield i*i

gen = my_gen()

for i in range(5):
    try:
        print(next(gen))
    except StopIteration:
        print("done")

print('after 5')

for i in range(10):
    try:
        print(next(gen))
    except StopIteration:
        print("done")

print('no gen')

for i in range(10000):
    print(i*i**i)
    if i == 4:
        print('after 5')

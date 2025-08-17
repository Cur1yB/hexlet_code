from functools import wraps


numbers = []


def my_decorator(func):
    '''Print before and after of function'''
    @wraps(func)
    def wrapper(*args, **kwargs):
        '''Its a wrapper'''
        print('Before')
        result = func(*args, **kwargs)
        print('After')
        return result

    return wrapper

def outer():
    '''add numbers to list and count them'''
    counter = 0
    @my_decorator
    def add_number_to_list(number: int):
        numbers.append(number)
        if number > 0:
            nonlocal counter
            counter += 1
        print(f'{numbers=}')
        print(f'{counter=}')
    return add_number_to_list

'''print(outer.__doc__)

my_closer = outer()
if __name__ == "__main__":
    for i in range(10):
        my_closer(i)
'''

def my_decorator_with_params(a, b):
    def my_decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            print(f'{a=}')
            print(f'{b=}')
            result = func(*args, **kwargs)
            return result
        return wrapper
    return my_decorator

'''src/solution.py

В этот раз вы снова будете реализовывать мемоизирующий декоратор "memoizing". Но на этот раз декоратор должен принимать аргумент, задающий максимальное количество запоминаемых значений. При превышении количества запомненных значений лишние должны быть отброшены, причём сначала — самые старые.

@memoizing(3)
def f(x):
    print('Calculating...')
    return x * 10

f(1)
# => Calculating...
# 10
f(1)  # будет "вспомнено"
# 10
f(2)
# => Calculating...
# 20
f(3)
# => Calculating...
# 30
f(4)  # вытеснит запомненный результат для "1"
# => Calculating...
# 40
f(1)  # будет перевычислено
# => Calculating...
# 10

Подсказки

    Хоть в современном Python словарь и помнит, в каком порядке добавлялись ключи, но я не рекомендую строить логику, опираясь на это свойство. Используйте вспомогательную структуру для хранения порядка ключей.
'''

def memoizing(maxsize):
    def memoizing_decorator(func):
        cache = {}
        queue = []
        @wraps(func)
        def wrapper(*args, **kwargs):
            if args in cache:
                return cache[args]
            result = func(*args, **kwargs)
            if len(cache) >= maxsize:
                oldest_key = queue.pop(0)
                del cache[oldest_key]
            cache[args] = result
            queue.append(args)
            print(f'{cache=}\n{queue=}')
            return result
        return wrapper
    return memoizing_decorator

@memoizing(3)
def f(x):
    print('Calculating...')
    return x * 10

f(1)
# => Calculating...
# 10
f(1)  # будет "вспомнено"
# 10
f(2)
# => Calculating...
# 20
f(3)
# => Calculating...
# 30
f(4)  # вытеснит запомненный результат для "1"
# => Calculating...
# 40
f(1)  # будет перевычислено
# => Calculating...
# 10
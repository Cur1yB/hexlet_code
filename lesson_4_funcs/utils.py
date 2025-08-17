def add(left: int, right: int) -> int:
    """
    Return sum of left and right numbers.

    @param left: first number
    @param right: second number

    :return: sum of left and right numbers
    """
    sum_of_numbers = left + right
    return sum_of_numbers


def sub(left: int, right: int) -> int:
    """
    Return difference of left and right numbers.

    @param left: first number
    @param right: second number

    :return: difference of left and right numbers
    """
    difference_of_numbers = left - right
    return difference_of_numbers


def print_full_info(name: str, age: int, *, city: str, email: str, phone: int) -> None:
    """
    Print full info about user.

    @param name: user name
    @param age: user age
    @param city: user city
    @param email: user email
    @param phone: user phone
    """
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"City: {city}")
    print(f"Email: {email}")
    print(f"Phone: {phone}")

def print_cities(*cities: str, username: str = None,) -> None:
    print(f'{username=}')
    print(f'type of cities: {type(cities)}\n{cities=}')
    for i, city in enumerate(cities):
        print(i+1, city)

def print_car_info(*available_cities, **car_info: str) -> None:
    print(f'Type of car_info: {type(car_info)}\n{car_info=}')
    for key, value in car_info.items():
        row = key.ljust(7) + '|  ' + str(value)
        print(row)
    print('\n')
    print(f"{car_info['brand']} {car_info['model']} is available in:")
    for i, city in enumerate(available_cities):
        print(i+1, city)

def example(a, b, *args, default=10, **kwargs):
    ...

def func(a, b):
    return (a, b)
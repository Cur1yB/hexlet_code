from utils import add, sub, print_full_info, print_cities, print_car_info, func


if __name__ == "__main__":
    # print(add(1, 2))
    # print(sub(5, right=2))    
    # print_full_info('Ivan', 23, email='ivan@abv.bg', phone=1234567890, city='Moscow')
    # print_cities('Moscow', 'Adler', 'Sochi', username='ivan_ivanov')
    #print_car_info('Moscow', 'S. Petersburg', 'Perm', 
    #               brand='bmw', model='x5', engine="gas", weight=2300)
    # numbers = [5, 6]
    # a, b = func(*numbers)
    # print(a, b, sep='\n')
    summ = lambda a, b: a + b

    def summ2(a, b):
        return a + b
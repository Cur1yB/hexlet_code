from typing import List
from prompt import integer

CENSOR_MAPPER = {
    0: 'G',
    13: 'R13',
    18: 'R18',
}



class GameShop:
    def __init__(self, name: str, store: List['Game'] = None):
        self.name = name
        if store is None:
            store = []
        self.store = store

    def find_game(self, choosed_game: str):
        found_game = [game for game in self.store if game.name == choosed_game]
        if found_game:
            return found_game[0]    
        else:
            print(f'Game [{choosed_game}] not found')

    def buy_game(self, user: 'User', choosed_game: str):
        game_for_buy = self.find_game(choosed_game)
        if not game_for_buy:
            return None
        if user.wallet.amount_money >= game_for_buy.price:
            if game_for_buy.censor_level <= user.censor_level:
                user.library.list_games.append(game_for_buy)
                user.wallet.withdraw(game_for_buy.price)
                print(f'Game [{game_for_buy.name}] added in your library')
            else:
                print(f'Your censor level is [{user.censor_level}], but game [{game_for_buy.name}] censor level is [{game_for_buy.censor_level}]')

    def list_games(self):
        for id, game in enumerate(self.store):
            print(str(id) + ':', game)
            print('=' * 20)

class Game:
    def __init__(self, name: str, price: int, rating: float, censor_level: str):
        self.name = name
        self._price = price
        self.rating = rating
        self.censor_level = censor_level

    @property
    def price(self):
        return self._price
    
    @price.setter
    def price(self, new_price):
        if new_price < 0:
            raise RuntimeError({
                f'Wrong price - [{new_price}], Price must be > 0'
            })
        self._price = new_price

    def __str__(self):
        game_name = f'Name: {self.name}\nPrice: {self.price} rub\nRating: {self.rating}'
        return game_name

class Wallet:
    def __init__(self, amount_money: int):
        self.amount_money = amount_money

    def deposit(self, amount_money):
        self.amount_money += amount_money

    def withdraw(self, amount_money):
        if self.amount_money >= amount_money:
            self.amount_money -= amount_money
        else:
            print(f'Not enough money, you have only {self.amount_money} rub')


class User:
    def __init__(self, name: str, age: int, amount_money: int = 0):
        self.name = name
        self._age = age
        self.wallet = Wallet(
            amount_money=amount_money,
        )
        self.library = Library()
        self.censor_level = self.choice_censor()

    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, new_age):
        if new_age < 0:
            raise RuntimeError({
                f'Wrong age - [{new_age}], Age must be > 0'
            })

        if new_age < self.age:
            raise RuntimeError({
                f'Wrong age - [{new_age}], Age must be > {self.age}'
            })

        self._age = new_age


    def choice_censor(self):
        rating = None
        for key, value in CENSOR_MAPPER.items():
            if self.age >= key:
                rating = value
        return rating

class Library:
    def __init__(self):
        self.list_games = []

    def show_games(self):
        if not self.list_games:
            print('You have no games')
            return None
        for game in self.list_games:
            print(game)
            print('=' * 20)

    def __len__(self):
        return len(self.list_games)

class Interface:

    id = 0

    def __init__(self, shop_name):
        self.users = {}
        self.gameshop = GameShop(
            name=shop_name,
        )

    def find_user(self, user_name: str) -> User: # O(n)
        for _, user in self.users.items():
            if user.name == user_name:
                return user
            else:
                print(f'User [{user_name}] not found')


    def increment_id(self):
        self.id += 1

    
    def add_game_in_store(self, name: str, price: int, rating: float, censor_level: str):
        if censor_level not in CENSOR_MAPPER.values():
            raise RuntimeError({f'Wrong censor level - [{censor_level}]'})
        game = Game(
            name=name,
            price=price,
            rating=rating,
            censor_level=censor_level,
        )   
        self.gameshop.store.append(game)
        print(f'Game [{name}] added in store')

    def add_user(self, name: str, age: int, amount_money: int):
        user = User(
            name=name,
            age=age,
            amount_money=amount_money,
        )
        self.users[self.id] = user
        self.increment_id()
        return user


def factory_games(gameshop: GameShop):
    mario = Game(
        name='Mario',
        price=100,
        rating=4.5,
        censor_level='G',
    )
    cod = Game(
        name='Call of Duty',
        price=150,
        rating=4.5,
        censor_level='R13',
    )
    contra = Game(
        name='Contra',
        price=120,
        rating=4.5,
        censor_level='R18',
    )
    mk = Game(
        name='Mortal Kombat',
        price=110,
        rating=4.5,
        censor_level='R18',
    )
    games = [mario, cod, contra, mk]
    gameshop.store.extend(games)

interface = Interface(
    shop_name='GameShop',
)

START_MESSAGE = '''Input your choice:
0. Exit
1. Show all games in store
2. Show my money
3. Show my game list
'''

START_MESSAGE_ADMIN = START_MESSAGE + '''4. Add game in store
5. Add user
'''



def process_shopping():
    factory_games(interface.gameshop)
    name = input('Enter your name:\n>>> ').strip()
    age = integer('Enter your age:\n>>> ')
    amount_money = integer('Enter your amount money:\n>>> ')
    if user := interface.find_user(name):
        current_user = user
    else:
        current_user = interface.add_user(
            name=name,
            age=age,
            amount_money=amount_money,
        )
    start_message = START_MESSAGE_ADMIN if current_user.name == 'Admin' else START_MESSAGE
    while True:
        print(start_message)
        choice = integer('>>> ')
        if choice == 0:
            print(f'Bye {current_user.name}')
            break
        elif choice == 1:
            print(f'Games in store:')
            interface.gameshop.list_games()
            user_game_choice = integer('Choose game ([-1] if you dont want buy game):\n>>> ')
            if user_game_choice == -1:
                continue
            try:
                choosed_game = interface.gameshop.store[user_game_choice].name
            except IndexError:
                print('Wrong game choice')
            interface.gameshop.buy_game(
                user=current_user,
                choosed_game=choosed_game
            )
        elif choice == 2:
            print(f'You have {current_user.wallet.amount_money} rub')
        elif choice == 3:
            print('Your games:')
            current_user.library.show_games()
        elif choice == 4 and current_user.name == 'Admin':
            censor_level = None
            while not censor_level:
                censor_level = input('Enter game censor level:\n>>> ')
                if censor_level not in CENSOR_MAPPER.values():
                    censor_level = None
                    print('Wrong censor level')
            game_name = input('Enter game name:\n>>> ')
            price = integer('Enter game price:\n>>> ')
            rating = float(input('Enter game rating:\n>>> '))
            interface.add_game_in_store(
                name=game_name,
                price=price,
                rating=rating,
                censor_level=censor_level,
            )
        elif choice == 5 and current_user.name == 'Admin':
            name = input('Enter user name:\n>>> ')
            age = integer('Enter user age:\n>>> ')
            amount_money = integer('Enter user amount money:\n>>> ')
            interface.add_user(
                name=name,
                age=age,
                amount_money=amount_money,
            )

if __name__ == '__main__':
    process_shopping()
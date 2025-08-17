'''
Smartphone, Laptop, -> ram, chip, memory # SmartDevices
Tv, -> screen_size, # ScreenDevices
Kettle, VacuumCleaner, -> powered_supply# ElectricalDevices -> length_wire # WiredDevices'''

from abc import abstractmethod, ABC

class BaseProduct(ABC):
    counter = 0
    @staticmethod
    def get_counter():
        return BaseProduct.counter
    
    @property
    def sale(self):
        return self._price / 100 * 0.9

    def __init__(self, _price: int, weight: float, name: str):
        self._price = _price # в копейках
        self.weight = weight
        self.name = name
        self.a = []
        BaseProduct.counter += 1
    
    @classmethod
    def from_dict(cls, data: dict):
        base = super().__new__(cls)
        BaseProduct.counter += 1
        for key, value in data.items():
            setattr(base, key, value)
        return base        

    @property
    def price(self):
        price = f'{self._price // 100} рублей {int(self._price * 100) % 100} копеек'
        return price
    
    @price.setter
    def price(self, new_price: float):
        if new_price != self._price:
            self._price = int(new_price * 100)
            print(f"Цена теперь {self.price}")

    @abstractmethod
    def __str__(self):
        output = f"Название: {self.name}\nВес : {self.weight}\nЦена: {self.price}"
        return output
    
    def __hash__(self):
        hash_line = self.get_json_view()
        return hash(hash_line)
        
    def get_json_view(self):
        json_line = '{'
        for key in self.__dict__.keys():
            if key != 'counter':
                json_line += f'"{key}": "{getattr(self, key)}", '
        json_line += '}'
        return json_line


class ScreenDevice(ABC):
    def __init__(self, screen_size: int):
        self.screen_size = screen_size
    @abstractmethod
    def __str__(self):
        output = f"\nРазмер экрана: {self.screen_size}"
        return output

class SmartDevice(ABC):
    def __init__(self, ram: int, chip: str, memory: int):
        self.ram = ram
        self.chip = chip
        self.memory = memory
    @abstractmethod
    def __str__(self):
        output = f"\nОбъем оперативной памяти: {self.ram}\nПроцессор: {self.chip}\nОбъем памяти: {self.memory}"
        return output

class WiredDevice(ABC):
    def __init__(self, wire_length: int):
        self.wire_length = wire_length
    @abstractmethod
    def __str__(self):
        output = f"\nДлина провода: {self.wire_length}"
        return output
    
class SmartPhone(BaseProduct, SmartDevice, ScreenDevice):
    def __init__(self, _price: int, weight: float, name: str, ram: int, chip: str, memory: int, screen_size: int, is_5g: bool):
        BaseProduct.__init__(self, _price, weight, name)
        SmartDevice.__init__(self, ram, chip, memory)
        ScreenDevice.__init__(self, screen_size)
        self.is_5g = is_5g

    def __str__(self):
        output = BaseProduct.__str__(self)
        output += SmartDevice.__str__(self)
        output += ScreenDevice.__str__(self)
        output += f"\n5G: {'+' if self.is_5g else '-'}"
        return output

iphone = SmartPhone(
    _price=100000,
    weight=1.5,
    name="iPhone 14",
    ram=8,
    chip="Apple A15 Bionic",
    memory=128,
    screen_size=6.1,
    is_5g=True
)

# iphone.price = 120000
print(iphone)

samsung = SmartPhone.from_dict(
    {
        'name': 'Samsung Galaxy S21',
        '_price': 150000,
        'weight': 1.8,
        'ram': 12,
        'chip': 'Samsung Exynos 990',
        'memory': 256,
        'screen_size': 6.7,
        'is_5g': True
    }
)



samsung.price = 160000
print(f'{samsung.sale=}')

print('Создано объектов:', BaseProduct.get_counter())
print({
    samsung: 1
})


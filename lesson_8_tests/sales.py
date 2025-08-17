def calculate_sale(price: int, sale_percent: int, product_name: str) -> int:
    if sale_percent < 0:
        raise ValueError("Sale percent must be positive")
    if not isinstance(product_name, str):
        raise TypeError("Product name must be a string")
    result = price - (price / 100 * sale_percent)
    result_int = int(result)
    return result_int

class SendEmail():
    def send_email(self):
        print("Email sent")
        with open('email.txt', 'w') as file:
            for _ in range(10):
                file.write("This file don't should exists\n")

    def email_input(self):
        email = input('Enter email: ')
        print('Email: ', email)
        return email
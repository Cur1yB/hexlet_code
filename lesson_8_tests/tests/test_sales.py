from sales import calculate_sale, SendEmail
import pytest
from unittest import TestCase, mock
import random
import os
import unittest

@pytest.fixture
def product_name():
    products = [
        'refrigerator',
        'laptop',
        'table',
    ]
    return random.choice(products)

@pytest.fixture
def email_sender():
    email_sender = SendEmail()
    return email_sender

class TestSales(TestCase):
    def test_calculate_sale(self):
        result = calculate_sale(1000, 10, '1121')
        self.assertEqual(result, 900)

    def test_calculate_sale_negative(self):
        with self.assertRaises(ValueError):
            calculate_sale(
                100,
                -10,
                '1121'
            )

@pytest.mark.parametrize(
    "price,percent_sale,expected",
    [
        (1000, 10, 900),
        (2000, 20, 1600),
        (500, 5, 475),
    ]
)
def test_calculate_sale(price, percent_sale, expected, product_name):
    result = calculate_sale(price, percent_sale, product_name)
    assert result == expected
    assert type(result) == int

@pytest.mark.parametrize(
    'price,percent_sale',
    [
        (100, -10),
        (100, -1),
    ]
)
def test_calculate_sale_negative(price, percent_sale, product_name):
    with pytest.raises(ValueError):
        calculate_sale(
            price,
            percent_sale,
            product_name   
        )

@pytest.mark.parametrize(
        'price,percent_sale, product_name_',
        [
            (100, 10, 1000),
            (100, 10, True),
            (100, 10, 1000.5),
            (100, 10, None),
            (100, 10, []),
            (100, 10, {}),
            (100, 10, (100,)),

        ]
)
def test_calculate_sale_product_name_not_str(price, percent_sale, product_name_):
    with pytest.raises(TypeError):
        calculate_sale(
            price,
            percent_sale,
            product_name_
        )

def test_send_email(monkeypatch, email_sender):
    def monkeypatch_send_email():
        return True
    
    monkeypatch.setattr(email_sender,'send_email', monkeypatch_send_email)
    email_sender.send_email()
    files = os.listdir('/home/alexandr/hexlet/course/lesson_8_tests/')
    assert 'email.txt' not in files

def test_input_email(email_sender):
    with mock.patch('builtins.input', return_value='test@test.com'):
        assert email_sender.email_input() == 'test@test.com'

def test_send_email_mock(email_sender):    
    with mock.patch("sales.SendEmail.send_email", return_value=True):
        assert email_sender.send_email() == True
    files = os.listdir('/home/alexandr/hexlet/course/lesson_8_tests/')
    assert 'email.txt' not in files


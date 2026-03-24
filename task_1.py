import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items

    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError ('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        if name not in self.__item_price:
            raise NameError ('Позиция отсутствует в товарном справочнике')
        self.__name_items.append(name)
        self.__number_items += 1

    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError ('Позиция отсутствует в чеке')
        self.__name_items.remove(name)
        self.__number_items -= 1


    def check_amount(self):
        result = 0
        total = []
        for item in self.__name_items:
            if item in self.__item_price:
                total.append(self.__item_price[item])
                if len(total) > 10:
                    result = sum(total) * (100 - 10) / 100  # Общая сумма с учетом скидки
                else:
                    result = sum(total) # Общая стоимость без учета скидки
        return f'ИТОГ {result}'

    # НДС 20%
    def _twenty_percent_tax_calculation(self):
        result = 0
        twenty_percent_tax = []
        total = []
        for item_name in self.__name_items:
            if item_name in self.__tax_rate and self.__tax_rate[item_name] == 20:
                twenty_percent_tax.append(item_name)
        for item_name_tax in twenty_percent_tax:
            if item_name_tax in self.__item_price:
                total.append(self.__item_price[item_name_tax])
                if len(total) > 10:
                    result = (sum(total) * (100 - 10) / 100) * 0.2  # Общая сумма НДС с учетом скидки
                else:
                    result = sum(total) * 0.2 # Общая сумма НДС Без учета скидки
        return result

    # НДС 10%
    def _ten_percent_tax_calculation(self):
        result = 0
        ten_percent_tax = []
        total = []
        for item_name in self.__name_items:
            if item_name in self.__tax_rate and self.__tax_rate[item_name] == 10:
                ten_percent_tax.append(item_name)
        for item_name_tax in ten_percent_tax:
            if item_name_tax in self.__item_price:
                total.append(self.__item_price[item_name_tax])
                if len(total) > 10:
                    result = (sum(total) * (100 - 10) / 100) * 0.1  # Общая сумма НДС с учетом скидки
                else:
                    result = sum(total) * 0.1 # Общая сумма НДС Без учета скидки
        return result

    def total_tax(self):
        vat_sum = self._twenty_percent_tax_calculation() + self._ten_percent_tax_calculation()
        return f'Общая сумма НДС = {vat_sum}'

    @staticmethod
    def get_telephone_number(telephone_number):
        if type(telephone_number) != int:
            raise ValueError ('Необходимо ввести цифры')
        telephone_number_str = str(telephone_number)
        if len(telephone_number_str) != 10:
            raise ValueError ('Необходимо ввести 10 цифр после "+7"')
        return f'+7{telephone_number_str}'

    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()
        date = [
            ['часы', lambda x: x.hour],
            ['минуты', lambda x: x.minute],
            ['день', lambda x: x.day],
            ['месяц', lambda x: x.month],
            ['год', lambda x: x.year]
        ]
        for item in date:
            formatted_string = f'{item[0]}: {item[1](now)}'
            date_and_time.append(formatted_string)
        return date_and_time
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
        if (0 >= len(name) or len(name) > 40) :
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        elif  not (name in self.__item_price):
            raise NameError('Позиция отсутствует в товарном справочнике')
        else:
            self.name_items.append(name)
            self.__number_items += 1

    def delete_item_from_check(self, name):
        if  not (name in self.__name_items):
            raise NameError('Позиция отсутствует в чеке')
        else:
            self.name_items.remove(name)
            self.__number_items -= 1

    def check_amount(self):
        total = []
        for item in self.__name_items:
            total.append(self.__item_price[item])
        if len(self.__name_items) > 10:
            return 0.9*sum(total) #скидка 10%
        else:
            return sum(total)
        
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        for item in self.__name_items:
            if 20 == self.__tax_rate[item]:
                twenty_percent_tax.append(item)
        total = []
        for item in twenty_percent_tax:
            total.append(self.__item_price[item])
        #НДС для товаров со ставкой 20%
        if len(self.__name_items) > 10:
            return 0.2*0.9*sum(total) #скидка 10%
        else:
            return 0.2*sum(total)
    
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        for item in self.__name_items:
            if 10 == self.__tax_rate[item]:
                ten_percent_tax.append(item)
        total = []
        for item in ten_percent_tax:
            total.append(self.__item_price[item])
        #НДС для товаров со ставкой 20%
        if len(self.__name_items) > 10:
            return 0.1*0.9*sum(total) #скидка 10%
        else:
            return 0.1*sum(total)
        
    def total_tax(self):
        return self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()
    
    @staticmethod
    def get_telephone_number(telephone_number): #telephone_number - Это десять цифр после +7
        if not isinstance(telephone_number, int) :
            raise ValueError('Необходимо ввести цифры')
        elif  len(str(telephone_number)) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        else:
            return f"+7{telephone_number}"
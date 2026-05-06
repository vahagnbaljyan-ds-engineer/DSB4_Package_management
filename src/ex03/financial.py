# Принимать аргументы: sys.argv[1] — тикер, sys.argv[2] — поле таблицы
# Формировать URL: https://finance.yahoo.com/quote/{тикер}/financials
# Скачать страницу (requests.get)
# Распарсить через BeautifulSoup
# Найти таблицу/строку с нужным полем
# Извлечь значения (обычно 5 колонок)
# Вывести кортеж: ('Total Revenue', '134,249,000', '125,843,000', ...)
# Добавить time.sleep(5) перед запросом

import sys
import time
import requests
from bs4 import BeautifulSoup

def main():
    if len(sys.argv) != 3:
        print("Ошибка: нужно два аргумента: тикер и название поля")
        sys.exit(1)
    
    ticker = sys.argv[1]
    field_name = sys.argv[2]
    
    url = f"https://finance.yahoo.com/quote/{ticker}/financials?p={ticker}"
    
    time.sleep(5)
    
    response = requests.get(url)
    html_text = response.text
    
    soup = BeautifulSoup(html_text, 'html.parser')
    element = soup.find('div', class_='some-class')
    # Дальше нужно найти реальные классы на странице
    # и извлечь нужные данные

if __name__ == '__main__':
    main()
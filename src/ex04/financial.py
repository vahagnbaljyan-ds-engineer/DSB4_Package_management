#!/usr/bin/env python3

import sys
import time
import requests
from bs4 import BeautifulSoup

# функция делает запрос получает данные и возвращает кортеж
def parser(ticker, field_name):
    ticker = ticker.upper()
    url = f'https://finance.yahoo.com/quote/{ticker}/financials'
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
    }

    # выполняет запрос по указанному url с использованием заголовок HTTP-запроса
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        raise Exception(f'Ошибка: {response.status_code}')

    # полученный резальат BeautifulSoup модуль обрабатывает и превращает HTML-страницу в удобный для поиска вид
    soup = BeautifulSoup(response.text, 'html.parser')

    # ищем текст по названию field_name = Total Revenue
    text_element = soup.find(string=field_name)
    if not text_element:
        raise Exception(f'Ошибка: название поля "{field_name}" не найдено')

    # находим строку где этот текст расположен по родительскому Div и по названию класса row 
    row = text_element.find_parent('div', class_='row')
    if not row:
        raise Exception('Не найдена строка таблицы')

    # находим элементы внутри найденного Div использую название класса column
    cells = row.find_all('div', class_='column')
    if len(cells) < 5:
        raise Exception(f'Найдено только {len(cells)} значений, ожидается 5')
    
    # выделяем только цифры начиная со второй строки (первая строка это Total Revenue) 
    values = [cell.get_text(strip=True) for cell in cells[:5]]
    
    # возвращаем Total Revenue и цифры
    return (field_name,) + tuple(values)

def main():
    if len(sys.argv) != 3:
        raise Exception('Неверное количество входных данных')

    ticker = sys.argv[1]
    field_name = sys.argv[2]

    time.sleep(5)

    result = parser(ticker, field_name)
    print(result)

if __name__ == '__main__':
    main()

    # ./ex03/financial.py 'MSFT' 'Total Revenue'
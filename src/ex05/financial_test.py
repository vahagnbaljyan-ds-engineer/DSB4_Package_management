#!/usr/bin/env python3

import pytest
import time
import requests
from bs4 import BeautifulSoup

def parser(ticker, field_name):
    time.sleep(5)
    
    ticker = ticker.upper()
    url = f'https://finance.yahoo.com/quote/{ticker}/financials'
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
    }

    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        raise Exception(f'Ошибка: {response.status_code}')

    soup = BeautifulSoup(response.text, 'html.parser')

    text_element = soup.find(string=field_name)
    if not text_element:
        raise Exception(f'Ошибка: название поля "{field_name}" не найдено')

    row = text_element.find_parent('div', class_='row')
    if not row:
        raise Exception('Не найдена строка таблицы')

    cells = row.find_all('div', class_='column')
    if len(cells) < 5:
        raise Exception(f'Найдено только {len(cells)} значений, ожидается 5')
    
    values = [cell.get_text(strip=True) for cell in cells[:5]]
    
    return (field_name,) + tuple(values)

def test_returns_tuple():
    result = parser('MSFT', 'Total Revenue')
    assert isinstance(result, tuple)

def test_returns_correct_length():
    result = parser('MSFT', 'Total Revenue')
    assert len(result) == 6

def test_raises_exception_for_invalid_ticker():
    with pytest.raises(Exception):
        parser('INVALID_TICKER', 'Total Revenue')

if __name__ == '__main__':
    pytest.main([__file__, '-v'])

# ./ex05/financial_test.py
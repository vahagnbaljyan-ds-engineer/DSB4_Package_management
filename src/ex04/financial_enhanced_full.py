#!/usr/bin/env python3

import sys
import time
import concurrent.futures
import httpx
from bs4 import BeautifulSoup

# Глобальный клиент для переиспользования соединений
client = httpx.Client(timeout=30.0)

def parser(ticker, field_name):
    ticker = ticker.upper()
    url = f'https://finance.yahoo.com/quote/{ticker}/financials'
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "Referer": "https://finance.yahoo.com/",
    }

    max_retries = 3
    response = None
    
    for attempt in range(max_retries):
        try:
            # follow_redirects=True - ОБЯЗАТЕЛЬНО для httpx
            response = client.get(url, headers=headers, follow_redirects=True)
            
            # Rate limiting - ждём и пробуем снова
            if response.status_code == 429:
                wait_time = 2 ** attempt  # 1, 2, 4 секунды
                print(f"  {ticker}: Rate limit, ждём {wait_time} сек...")
                time.sleep(wait_time)
                continue
            
            # Успешный ответ
            if response.status_code == 200:
                break
                
            # Другая ошибка
            raise Exception(f'HTTP {response.status_code}')
            
        except httpx.TimeoutException:
            print(f"  {ticker}: Таймаут, попытка {attempt + 1}/{max_retries}")
            time.sleep(1)
            continue
        except Exception as e:
            if attempt == max_retries - 1:
                raise Exception(f'Ошибка соединения: {e}')
            time.sleep(1)
            continue
    else:
        raise Exception(f'Превышено количество попыток для {ticker}')

    # Парсинг HTML
    try:
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Ищем текст с названием поля
        text_element = soup.find(string=field_name)
        if not text_element:
            raise Exception(f'Название поля "{field_name}" не найдено')
        
        # Находим строку таблицы
        row = text_element.find_parent('div', class_='row')
        if not row:
            raise Exception('Строка таблицы не найдена')
        
        # Находим ячейки
        cells = row.find_all('div', class_='column')
        if len(cells) < 5:
            raise Exception(f'Найдено только {len(cells)} значений, ожидается 5')
        
        # Извлекаем значения (первая ячейка - название, остальные 4 - данные)
        values = [cell.get_text(strip=True) for cell in cells[1:5]]
        
        return (field_name,) + tuple(values)
        
    except Exception as e:
        raise Exception(f'Ошибка парсинга: {e}')

def main():
    if len(sys.argv) != 3:
        sys.exit(1)
    
    # Разделяем тикеры по запятой и убираем лишние пробелы
    ticker_parts = [t.strip() for t in sys.argv[1].split(',')]
    field_name = sys.argv[2]
        
    results = {}
    errors = {}
    
    # Параллельные запросы через ThreadPoolExecutor
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        # Отправляем все запросы
        future_to_ticker = {
            executor.submit(parser, ticker, field_name): ticker 
            for ticker in ticker_parts
        }
        
        # Собираем результаты по мере завершения
        for future in concurrent.futures.as_completed(future_to_ticker):
            ticker = future_to_ticker[future]
            try:
                result = future.result()
                results[ticker] = result
                print(f"{ticker}: {result}")
            except Exception as e:
                errors[ticker] = str(e)
                print(f"{ticker}: ОШИБКА - {e}")
    
if __name__ == '__main__':
    main()
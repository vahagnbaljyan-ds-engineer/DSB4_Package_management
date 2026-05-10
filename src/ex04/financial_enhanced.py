#!/usr/bin/env python3

import sys
import concurrent.futures
import httpx
from bs4 import BeautifulSoup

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

    response = client.get(url, headers=headers, follow_redirects=True)

    soup = BeautifulSoup(response.text, 'html.parser')
        
    text_element = soup.find(string=field_name)
    if not text_element:
        raise Exception(f'Название поля "{field_name}" не найдено')
        
    row = text_element.find_parent('div', class_='row')
    if not row:
        raise Exception('Строка таблицы не найдена')
        
    cells = row.find_all('div', class_='column')
    if len(cells) < 5:
        raise Exception(f'Найдено только {len(cells)} значений, ожидается 5')
        
    values = [cell.get_text(strip=True) for cell in cells[1:5]]
        
    return (field_name,) + tuple(values)

def main():
    if len(sys.argv) != 3:
        sys.exit(1)
    
    ticker_parts = [t.strip() for t in sys.argv[1].split(',')]
    field_name = sys.argv[2]
        
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        future_to_ticker = {
            executor.submit(parser, ticker, field_name): ticker 
            for ticker in ticker_parts
        }
        
        for future in concurrent.futures.as_completed(future_to_ticker):
            ticker = future_to_ticker[future]
            result = future.result()
            print(f"{ticker}: {result}")
    
if __name__ == '__main__':
    main()

# python3 -m cProfile -s tottime ex04/financial_enhanced.py 'MSFT' 'Total Revenue' > ex04/profiling-http.txt
# python3 -m cProfile -s ncalls ex04/financial_enhanced.py 'MSFT' 'Total Revenue' > ex04/profiling-ncalls.txt

# python3 -m cProfile -o ex04/profile_output.prof ex04/financial_enhanced.py 'MSFT' 'Total Revenue'
# python3 -c "import pstats; p = pstats.Stats('ex04/profile_output.prof'); p.sort_stats('cumulative').print_stats(5)" > ex04/pstats-cumulative.txt
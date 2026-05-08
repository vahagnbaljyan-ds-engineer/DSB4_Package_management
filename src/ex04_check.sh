#!/bin/bash

echo "========== ex04 Проверки =========="
echo ""

echo "1. Проверка активного окружения:"
echo "Текущий VIRTUAL_ENV: $VIRTUAL_ENV"
echo ""

echo "2. Проверка наличия всех файлов в ex04:"
ls -la ~/DSB4_Package_management.ID_1577671-1/src/ex04/
echo ""

echo "3. Проверка, что financial.py (копия из ex03) содержит time.sleep(5):"
grep -n "time.sleep(5)" ~/DSB4_Package_management.ID_1577671-1/src/ex04/financial.py && echo "✅ time.sleep(5) найден" || echo "❌ time.sleep(5) не найден"
echo ""

echo "4. Проверка, что financial_enhanced.py НЕ содержит time.sleep(5):"
if grep -q "time.sleep(5)" ~/DSB4_Package_management.ID_1577671-1/src/ex04/financial_enhanced.py; then
    echo "❌ ОШИБКА: time.sleep(5) найден в улучшенной версии"
else
    echo "✅ time.sleep(5) отсутствует"
fi
echo ""

echo "5. Проверка, что financial_enhanced.py использует httpx:"
grep -n "import httpx" ~/DSB4_Package_management.ID_1577671-1/src/ex04/financial_enhanced.py && echo "✅ httpx используется" || echo "❌ httpx не найден"
echo ""

echo "6. Проверка, что financial_enhanced.py использует ThreadPoolExecutor:"
grep -n "ThreadPoolExecutor" ~/DSB4_Package_management.ID_1577671-1/src/ex04/financial_enhanced.py && echo "✅ ThreadPoolExecutor используется" || echo "❌ ThreadPoolExecutor не найден"
echo ""

echo "7. Проверка, что financial_enhanced.py содержит follow_redirects=True:"
grep -n "follow_redirects" ~/DSB4_Package_management.ID_1577671-1/src/ex04/financial_enhanced.py && echo "✅ follow_redirects найден" || echo "❌ follow_redirects не найден"
echo ""

echo "8. Проверка, что financial_enhanced.py НЕ использует requests:"
if grep -q "import requests" ~/DSB4_Package_management.ID_1577671-1/src/ex04/financial_enhanced.py; then
    echo "❌ ОШИБКА: requests найден в улучшенной версии"
else
    echo "✅ requests отсутствует"
fi
echo ""

echo "9. Проверка, что financial_enhanced.py импортирует concurrent.futures:"
grep -n "import concurrent.futures" ~/DSB4_Package_management.ID_1577671-1/src/ex04/financial_enhanced.py && echo "✅ concurrent.futures импортирован" || echo "❌ concurrent.futures не найден"
echo ""

echo "10. Проверка, что financial_enhanced.py импортирует BeautifulSoup:"
grep -n "from bs4 import BeautifulSoup" ~/DSB4_Package_management.ID_1577671-1/src/ex04/financial_enhanced.py && echo "✅ BeautifulSoup импортирован" || echo "❌ BeautifulSoup не найден"
echo ""

echo "11. Тест: улучшенная версия с одним тикером (MSFT, Total Revenue):"
cd ~/DSB4_Package_management.ID_1577671-1/src
timeout 30 python3 ex04/financial_enhanced.py MSFT "Total Revenue"
echo ""

echo "12. Тест: улучшенная версия с несколькими тикерами (MSFT,AAPL,GOOGL, Total Revenue):"
timeout 30 python3 ex04/financial_enhanced.py "MSFT,AAPL,GOOGL" "Total Revenue"
echo ""

echo "========== Проверки завершены =========="
#!/bin/bash

echo "========== ex03 Проверки =========="
echo ""

echo "1. Проверка активного окружения:"
echo "Текущий VIRTUAL_ENV: $VIRTUAL_ENV"
echo ""

echo "2. Проверка, что используется BeautifulSoup в коде:"
grep -n "from bs4 import BeautifulSoup\|import BeautifulSoup" ~/DSB4_Package_management.ID_1577671-1/src/ex03/financial.py || echo "❌ BeautifulSoup не найден"
echo ""

echo "3. Проверка наличия time.sleep(5):"
grep -n "time.sleep(5)" ~/DSB4_Package_management.ID_1577671-1/src/ex03/financial.py || echo "❌ time.sleep(5) не найден"
echo ""

echo "4. Тест: MSFT, Total Revenue:"
cd ~/DSB4_Package_management.ID_1577671-1/src
python3 ex03/financial.py MSFT "Total Revenue"
echo ""

echo "5. Тест: AAPL, Gross Profit:"
python3 ex03/financial.py AAPL "Gross Profit"
echo ""

echo "6. Тест: несуществующий тикер (XXXXX, Total Revenue):"
python3 ex03/financial.py XXXXX "Total Revenue"
echo ""

echo "7. Тест: несуществующее поле (MSFT, NonExistentField):"
python3 ex03/financial.py MSFT "NonExistentField"
echo ""

echo "8. Проверка типа результата (должен быть кортеж):"
python3 ex03/financial.py MSFT "Total Revenue" | grep -q "^(" && echo "✅ Тип кортеж" || echo "❌ Не кортеж"
echo ""

echo "========== Проверки завершены =========="
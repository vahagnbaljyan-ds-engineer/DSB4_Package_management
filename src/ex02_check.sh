#!/bin/bash

echo "========== ex02 Проверки =========="
echo ""

echo "1. Проверка, что скрипт не содержит циклов (запрещены):"
grep -n "for\|while" ~/DSB4_Package_management.ID_1577671-1/src/ex02/librarian.py || echo "✅ Циклов не найдено"
echo ""

echo "2. Запуск librarian.py (установка через requirements.txt одной командой):"
cd ~/DSB4_Package_management.ID_1577671-1/src
python3 ex02/librarian.py
echo ""

echo "3. Проверка, что beautifulsoup4 и pytest установлены:"
pip freeze | grep -E "beautifulsoup4|pytest"
echo ""

echo "4. Проверка, что requirements.txt содержит версии:"
head -10 ~/DSB4_Package_management.ID_1577671-1/src/ex02/requirements.txt
echo ""

echo "========== Проверки завершены =========="

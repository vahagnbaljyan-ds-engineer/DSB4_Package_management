#!/bin/bash

echo "========== ex00 Проверки =========="
echo ""

echo "1. Shebang в venv.py:"
head -1 ~/DSB4_Package_management.ID_1577671-1/src/ex00/venv.py
echo ""

echo "2. Права на выполнение venv.py:"
ls -l ~/DSB4_Package_management.ID_1577671-1/src/ex00/venv.py
echo ""

echo "3. Активация окружения из папки ex00:"
source ~/DSB4_Package_management.ID_1577671-1/src/ex00/claritsh/bin/activate
echo "Окружение активировано. (claritsh) должно быть видно в строке терминала"
echo ""

echo "4. Проверка переменной VIRTUAL_ENV:"
echo $VIRTUAL_ENV
echo ""

echo "5. Запуск скрипта в активном окружении:"
cd ~/DSB4_Package_management.ID_1577671-1/src/ex00
./venv.py
echo ""

echo "========== Проверки завершены =========="

#!/bin/bash

echo "========== ex01 Проверки =========="
echo ""

echo "1. Проверка установки termgraph в окружении:"
pip freeze | grep termgraph
echo ""

echo "2 Содержимое data.csv:"
cat ~/DSB4_Package_management.ID_1577671-1/src/ex01/data.csv
echo ""

echo "3. Запуск pies_bars.sh из папки src:"
cd ~/DSB4_Package_management.ID_1577671-1/src
./ex01/pies_bars.sh
echo ""

echo "========== Проверки завершены =========="

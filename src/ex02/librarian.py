#!/usr/bin/env python3

import os
import subprocess

venv_path = os.environ.get('VIRTUAL_ENV')

if venv_path == "/home/vahagn/DSB4_Package_management.ID_1577671-1/src/ex00/claritsh":
    # Создаём requirements.txt с именами библиотек
    with open('ex02/requirements.txt', 'w') as f:
        f.write('beautifulsoup4\n')
        f.write('pytest\n')
    
    # Устанавливаем библиотеки
    subprocess.run(["pip", "install", "-r", "ex02/requirements.txt"])
    
    # Получаем список всех установленных пакетов
    result = subprocess.run(["pip", "freeze"], capture_output=True, text=True)
    
    # Выводим в терминал
    print(result.stdout)
    
    # Перезаписываем requirements.txt полным списком
    with open('ex02/requirements.txt', 'w') as f:
        f.write(result.stdout)
else:
    print("Ошибка: активируй окружение claritsh")
    exit(1)

# ./ex02/librarian.py

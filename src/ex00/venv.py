#!/usr/bin/env python3

# Импорт модуля os
import os

def main():
    # Получает переменную окружения VIRTUAL_ENV
    # Когда окружение активно — переменная VIRTUAL_ENV указывает на папку окружения.
    # Когда окружение деактивировано — os.environ.get('VIRTUAL_ENV') вернёт None
    venv_path = os.environ.get('VIRTUAL_ENV')
    if venv_path:
        print(f"Your current virtual env is {venv_path}")
    else:
        print("VIRTUAL_ENV = none")

if __name__ == '__main__':
    main()

# ./ex00/venv.py
# source ~/DSB4_Package_management.ID_1577671-1/src/ex00/claritsh/bin/activate
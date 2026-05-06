# python3 ex02/librarian.py
# source ~/Claritsh/bin/activate
# deactivate

import os
import subprocess

venv_path = os.environ.get('VIRTUAL_ENV')
# проверяем что скрипт запущен в нужном вертуальном среде
if (venv_path == "/home/vahagn/Claritsh"):
    # создаем такстовый файл requirements.txt и записываем туда библиотки для установки
    with open('requirements.txt', 'w') as f:
        f.write('beautifulsoup4\n')
        f.write('pytest\n')
    # запускаем текстовый файл для установки библиотек
    subprocess.run(["pip", "install", "-r", "requirements.txt"])
    result = subprocess.run(["pip", "freeze"], capture_output=True, text=True)
    # после установки в такстовый файл requirements.txt пишем список всех установленных пакетов
    print(result.stdout)
    with open('requirements.txt', 'w') as f:
        f.write(result.stdout)
else:
    print("Ошибка: активируй окружение Claritsh")
    exit(1)



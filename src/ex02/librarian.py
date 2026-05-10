#!/usr/bin/env python3

import os
import subprocess

def main():
    venv_path = os.environ.get('VIRTUAL_ENV')
    
    if not venv_path or not venv_path.endswith('claritsh'):
        raise Exception("Ошибка: активируй окружение claritsh")
    
    with open('ex02/requirements.txt', 'w') as f:
        f.write('beautifulsoup4\n')
        f.write('pytest\n')
    
    subprocess.run(["pip", "install", "-r", "ex02/requirements.txt"])
    
    result = subprocess.run(["pip", "freeze"], capture_output=True, text=True)
    packages = result.stdout
    
    print(packages)
    
    with open('ex02/requirements.txt', 'w') as f:
        f.write(packages)

if __name__ == '__main__':
    main()

# ./ex02/librarian.py
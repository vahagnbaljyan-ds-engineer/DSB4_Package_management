#!/usr/bin/env python3

import os

def main():
    venv_path = os.environ.get('VIRTUAL_ENV')
    if venv_path:
        print(f"Your current virtual env is {venv_path}")
    else:
        print("VIRTUAL_ENV = none")

if __name__ == '__main__':
    main()

# ./ex00/venv.py
# source ~/DSB4_Package_management.ID_1577671-1/src/ex00/claritsh/bin/activate
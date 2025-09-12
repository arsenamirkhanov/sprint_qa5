import os

def run_tests():
    # Запускаем pytest для папки tests
    os.system("python -m pytest tests/ -v")

if __name__ == "__main__":
    run_tests()
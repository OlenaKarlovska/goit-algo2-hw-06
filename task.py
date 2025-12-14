''' Завдання 1. Перевірка унікальності паролів за допомогою фільтра Блума

Створіть функцію для перевірки унікальності паролів за допомогою фільтра Блума. Ця функція має визначати, чи використовувався пароль раніше, без необхідності зберігати самі паролі.

﻿Технічні умови
1. Реалізуйте клас BloomFilter, який забезпечує додавання елементів до фільтра та перевірку наявності елемента у фільтрі.
2. Реалізуйте функцію check_password_uniqueness, яка використовує екземпляр BloomFilter та перевіряє список нових паролів на унікальність. Вона має повертати результат перевірки для кожного пароля.
3. Забезпечте коректну обробку всіх типів даних. Паролі слід обробляти просто як рядки, без хешування. Порожні або некоректні значення також мають бути враховані та оброблені належним чином.
4. Функція та клас мають працювати з великими наборами даних, використовуючи мінімум пам’яті.

Критерії прийняття
📌 Критерії прийняття домашнього завдання є обов’язковою умовою розгляду завдання ментором. Якщо якийсь з критеріїв не виконано, ДЗ відправляється ментором на доопрацювання без оцінювання. Якщо вам «тільки уточнити»😉 або ви «застопорилися» на якомусь з етапів виконання — звертайтеся до ментора у Slack.
1. Клас BloomFilter реалізує логіку роботи з фільтром Блума (20 балів).
2. Функція check_password_uniqueness перевіряє нові паролі, використовуючи переданий фільтр (20 балів).
3. Код виконує приклад використання відповідно до очікуваних результатів (10 балів).

Приклад використання
if __name__ == "__main__":
    # Ініціалізація фільтра Блума
    bloom = BloomFilter(size=1000, num_hashes=3)
    # Додавання існуючих паролів
    existing_passwords = ["password123", "admin123", "qwerty123"]
    for password in existing_passwords:
        bloom.add(password)
    # Перевірка нових паролів
    new_passwords_to_check = ["password123", "newpassword", "admin123", "guest"]
    results = check_password_uniqueness(bloom, new_passwords_to_check)
    # Виведення результатів
    for password, status in results.items():
        print(f"Пароль '{password}' - {status}.")'''

import hashlib

class BloomFilter:
    def __init__(self, size: int, num_hashes: int):
        if size <= 0 or num_hashes <= 0:
            raise ValueError("size та num_hashes мають бути додатними числами")
        self.size = size
        self.num_hashes = num_hashes
        self.bit_array = [0] * size
    def _hashes(self, item: str):
        for i in range(self.num_hashes):
            combined = f"{item}{i}".encode("utf-8")
            digest = hashlib.sha256(combined).hexdigest()
            yield int(digest, 16) % self.size
    def add(self, item: str):
        if not isinstance(item, str):
            return
        for index in self._hashes(item):
            self.bit_array[index] = 1
    def contains(self, item: str) -> bool:
        if not isinstance(item, str):
            return False
        return all(self.bit_array[index] == 1 for index in self._hashes(item))
def check_password_uniqueness(bloom_filter: BloomFilter, passwords):
    results = {}
    for password in passwords:
        if not isinstance(password, str) or password == "":
            results[password] = "некоректне значення"
            continue
        if bloom_filter.contains(password):
            results[password] = "вже використаний"
        else:
            results[password] = "унікальний"
            bloom_filter.add(password)
    return results
if __name__ == "__main__":
    # Ініціалізація фільтра Блума
    bloom = BloomFilter(size=1000, num_hashes=3)
    # Додавання існуючих паролів
    existing_passwords = ["password123", "admin123", "qwerty123"]
    for password in existing_passwords:
        bloom.add(password)
    # Перевірка нових паролів
    new_passwords_to_check = ["password123", "newpassword", "admin123", "guest"]
    results = check_password_uniqueness(bloom, new_passwords_to_check)
    # Виведення результатів
    for password, status in results.items():
        print(f"Пароль '{password}' — {status}.")

''' Завдання 2. Порівняння продуктивності HyperLogLog із точним підрахунком унікальних елементів

Створіть скрипт для порівняння точного підрахунку унікальних елементів та підрахунку за допомогою HyperLogLog.

Технічні умови
1. Завантажте набір даних із реального лог-файлу lms-stage-access.log, що містить інформацію про IP-адреси.
2. Реалізуйте метод для точного підрахунку унікальних IP-адрес за допомогою структури set.
3. Реалізуйте метод для наближеного підрахунку унікальних IP-адрес за допомогою HyperLogLog.
4. Проведіть порівняння методів за часом виконання.

Критерії прийняття
1. Метод завантаження даних обробляє лог-файл, ігноруючи некоректні рядки (10 балів).
2. Функція точного підрахунку повертає правильну кількість унікальних IP-адрес (10 балів).
3. HyperLogLog показує результат із прийнятною похибкою (10 балів).
4. Результати порівняння представлені у вигляді таблиці (10 балів).
5. Код є адаптованим до великих наборів даних (10 балів).'''

import time
import re
from datasketch import HyperLogLog

LOG_FILE = r"c:\Users\Rui\Desktop\11.Design and Analysis of Algorithms\tema_5\lms-stage-access.log"
IP_REGEX = re.compile(r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b")

def load_ips_from_log(file_path: str):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
        for line in file:
            match = IP_REGEX.search(line)
            if match:
                yield match.group()
def exact_unique_count(ips):
    unique_ips = set(ips)
    return len(unique_ips)
def hyperloglog_count(ips, p=12):
    hll = HyperLogLog(p=p)
    for ip in ips:
        hll.update(ip.encode("utf-8"))
    return int(hll.count())
def main():
    # Завантаження даних
    ips = list(load_ips_from_log(LOG_FILE))
    # Точний підрахунок
    start = time.time()
    exact_count = exact_unique_count(ips)
    exact_time = time.time() - start
    # HyperLogLog
    start = time.time()
    hll_count = hyperloglog_count(ips)
    hll_time = time.time() - start
    # Виведення таблиці
    print("\nРезультати порівняння:\n")
    print(f"{'':25}{'Точний підрахунок':>20}{'HyperLogLog':>15}")
    print(f"{'Унікальні елементи':25}{exact_count:>20.1f}{hll_count:>15.1f}")
    print(f"{'Час виконання (сек.)':25}{exact_time:>20.2f}{hll_time:>15.2f}")
if __name__ == "__main__":
    main()

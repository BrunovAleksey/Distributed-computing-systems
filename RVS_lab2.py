import threading, time, random
from typing import Dict

#Изначальный код
'''
class Account:
    def __init__(self, acc_id, balance):
        self.acc_id = acc_id
        self.balance = balance

    def __repr__(self):
        return f"Acc({self.acc_id}, {self.balance})"


def transfer(a: Account, b: Account, amount: int):
    if a.balance >= amount:
        tmp = a.balance
        time.sleep(0.001)
        a.balance = tmp - amount
        b.balance += amount


def run():
    start_time = time.time()
    N_acc = 3
    N_transfer = 100
    accounts = [Account(i, 1000) for i in range(N_acc)]
    start_total = sum(x.balance for x in accounts)
    threads = []
    for _ in range(N_transfer):
        a, b = random.sample(accounts, 2)
        t = threading.Thread(target=transfer, args=(a, b, 5))
        t.start();
        threads.append(t)
    for t in threads: t.join()
    end_total = sum(x.balance for x in accounts)

    end_time = time.time()
    execution_time = end_time - start_time

    print("Без блокировок:", accounts, "Сумма:", start_total, "→", end_total)
    print(f"Время выполнения: {execution_time:.2f} секунд")


if __name__ == "__main__":
    run()
'''
'''
#Использование блокировки(общий замок)

class Account:
    def __init__(self, acc_id, balance):
        self.acc_id = acc_id
        self.balance = balance

    def __repr__(self):
        return f"Acc({self.acc_id}, {self.balance})"

lock_transfer = threading.Lock()

def transfer(a: Account, b: Account, amount: int):
    with lock_transfer:
        if a.balance >= amount:
            tmp = a.balance
            time.sleep(0.001)  
            a.balance = tmp - amount
            b.balance += amount


def run():
    start_time = time.time()
    N_acc = 3
    N_transfer = 300
    accounts = [Account(i, 1000) for i in range(N_acc)]
    start_total = sum(x.balance for x in accounts)
    threads = []
    for _ in range(N_transfer):
        a, b = random.sample(accounts, 2)
        t = threading.Thread(target=transfer, args=(a, b, 5))
        t.start();
        threads.append(t)
    for t in threads: t.join()
    end_total = sum(x.balance for x in accounts)

    end_time = time.time()
    execution_time = end_time - start_time

    print("Без блокировок:", accounts, "Сумма:", start_total, "→", end_total)
    print(f"Время выполнения: {execution_time:.2f} секунд")


if __name__ == "__main__":
    run()
'''


#Упорядоченные блокировки
class ThreadSafeAccount:
    def __init__(self, acc_id, balance):
        self.acc_id = acc_id
        self._balance = balance
        self._lock = threading.Lock()

    @property
    def balance(self):
        with self._lock:
            return self._balance

    def transfer_to(self, target: 'ThreadSafeAccount', amount: int) -> bool:
        # Упорядочиваем блокировки для избежания deadlock
        first, second = (self, target) if self.acc_id < target.acc_id else (target, self)

        with first._lock:
            with second._lock:
                if self._balance >= amount:
                    self._balance -= amount
                    target._balance += amount
                    return True
        return False

    def __repr__(self):
        return f"Acc({self.acc_id}, {self.balance})"


def transfer_worker(transfers_queue):
    for transfer_data in transfers_queue:
        a, b, amount = transfer_data
        a.transfer_to(b, amount)


def run():
    start_time = time.time()
    N_acc = 3
    N_transfer = 200
    accounts = [ThreadSafeAccount(i, 1000) for i in range(N_acc)]
    start_total = sum(x.balance for x in accounts)

    # Создаем очередь переводов
    transfers = []
    for _ in range(N_transfer):
        a, b = random.sample(accounts, 2)
        transfers.append((a, b, 5))

    # Запускаем потоки для обработки переводов
    threads = []
    num_threads = 4
    chunk_size = len(transfers) // num_threads

    for i in range(num_threads):
        start_idx = i * chunk_size
        end_idx = start_idx + chunk_size if i < num_threads - 1 else len(transfers)
        chunk = transfers[start_idx:end_idx]
        t = threading.Thread(target=transfer_worker, args=(chunk,))
        t.start()
        threads.append(t)

    for t in threads: t.join()
    end_total = sum(x.balance for x in accounts)

    end_time = time.time()
    execution_time = end_time - start_time

    print("Без блокировок:", accounts, "Сумма:", start_total, "→", end_total)
    print(f"Время выполнения: {execution_time:.2f} секунд")


if __name__ == "__main__":
    run()

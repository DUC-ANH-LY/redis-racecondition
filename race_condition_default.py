import redis
import threading
import time

r = redis.Redis()

def spend(thread_id):
    balance = int(r.get("wallet:1"))
    print(f"Thread {thread_id} read {balance}")

    if balance >= 10:
        time.sleep(0.1)   # simulate delay
        r.set("wallet:1", balance - 10)
        print(f"Thread {thread_id} spent 10")

threads = []

for i in range(20):
    t = threading.Thread(target=spend, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Final balance:", r.get("wallet:1"))


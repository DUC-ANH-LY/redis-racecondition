import redis
import threading

r = redis.Redis()

def spend(thread_id):
    # Atomic decrement
    new_balance = r.decrby("wallet:1", 10)

    if new_balance >= 0:
        print(f"Thread {thread_id} spent 10. Balance now {new_balance}")
    else:
        # rollback if it went below zero
        r.incrby("wallet:1", 10)
        print(f"Thread {thread_id} failed — not enough funds")

threads = []

for i in range(20):
    t = threading.Thread(target=spend, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Final balance:", r.get("wallet:1"))

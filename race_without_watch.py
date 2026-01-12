import redis
import threading
import time

r = redis.Redis()

def spend(thread_id):
    balance = int(r.get("wallet:1"))
    time.sleep(0.1)

    with r.pipeline() as p:
        p.multi()
        p.set("wallet:1", balance - 10)
        p.execute()

    print(f"Thread {thread_id} spent 10")

# reset
r.set("wallet:1", 100)

threads = []
for i in range(5):
    t = threading.Thread(target=spend, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Final:", r.get("wallet:1"))

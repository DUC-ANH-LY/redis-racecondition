import redis
import threading
import time

r = redis.Redis()

def spend(thread_id):
    while True:
        try:
            with r.pipeline() as pipe:
                pipe.watch("wallet:1")

                balance = int(pipe.get("wallet:1"))
                print(f"Thread {thread_id} read {balance}")

                if balance < 10:
                    pipe.unwatch()
                    print(f"Thread {thread_id} not enough money")
                    return

                # Simulate network delay
                time.sleep(0.1)

                pipe.multi()
                pipe.set("wallet:1", balance - 10)
                pipe.execute()

                print(f"Thread {thread_id} spent 10")
                return

        except redis.WatchError:
            # Someone changed the value → retry
            print(f"Thread {thread_id} retrying...")
            continue


threads = []

for i in range(20):
    t = threading.Thread(target=spend, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Final balance:", r.get("wallet:1"))

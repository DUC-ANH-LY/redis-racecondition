import redis
import threading

r = redis.Redis()

lua = """
local balance = tonumber(redis.call("GET", KEYS[1]))
if balance >= tonumber(ARGV[1]) then
    redis.call("DECRBY", KEYS[1], ARGV[1])
    return 1
else
    return 0
end
"""

spend = r.register_script(lua)

def try_spend(thread_id):
    result = spend(keys=["wallet:1"], args=[10])

    if result == 1:
        print(f"Thread {thread_id} spent 10")
    else:
        print(f"Thread {thread_id} rejected — insufficient funds")

threads = []

for i in range(20):
    t = threading.Thread(target=try_spend, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Final balance:", r.get("wallet:1"))

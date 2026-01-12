- this is code for learning race condition in redis
- before running any script, please reset the `wallet:1` to `100`
- handle race condition by atomic oops, atomic operation or lua script ( run faster, reduce overhead io )
Redis provides commands that are atomic by design:
INCR
DECR
INCRBY
DECRBY
SETNX
GETSET
HINCRBY
ZINCRBY

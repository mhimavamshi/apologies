start = "i am sorry"
repeat = "i am sorry for saying"
bridge = "please again, i want to say,"
MAX = 100
SLEEP = 1
import random
import time
from collections import deque
history = deque([start])
for line in range(random.randint(1, MAX)): 
    print(bridge, ' '.join(history), end="\r", flush=True)
    history.appendleft(repeat)
    time.sleep(SLEEP)

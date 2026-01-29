start = "i am sorry"
repeat = "i am sorry for saying"
bridge = "please again, i want to say,"
MAX = 100
import random
from collections import deque
history = deque([start])
for line in range(random.randint(1, MAX)): 
    print(bridge, ' '.join(history))
    history.appendleft(repeat)

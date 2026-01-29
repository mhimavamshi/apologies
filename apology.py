start = "i am sorry"
repeat = "i am sorry for saying"
middle = "and please again,"
history = [start]
import random
for line in range(random.randint(1, 100)):
    print(middle)
    print(' '.join(history))
    history.insert(0, repeat)


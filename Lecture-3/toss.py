import random 
import time 

HEADS = 1
TAILS = 2 

side = random.randint(1,2)
print("Spinning...")
time.sleep(4)
if side == HEADS: 
    print("Heads..")
else: 
    print("Tails..")
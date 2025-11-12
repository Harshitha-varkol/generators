#DAPGF to generate fiboacci numbers

def generateFibo():
    a,b=0,1
    while True:
        yield a
        a,b=b,a+b
ref=generateFibo()

import time
for i in ref:
    print(i)
    time.sleep(0.3)
#DAPP to generate capital alphabets

def Alphabets(start,end):
    for i in range(start,end+1):
        yield chr(i)

gen=Alphabets(65,90)
print(type(gen))
for i in gen:
    print(i)

#DAPP to generate small alphabets

def Alphabets(start,end):
    for i in range(start,end+1):
        yield chr(i)

gen=Alphabets(96,122)
print(type(gen))
for i in gen:
    print(i)


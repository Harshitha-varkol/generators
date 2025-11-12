#DAPGF to generate natural numbers from 1 to given number

def naturalnum(no):
    for i in range(1,no+1):
        yield i
    # i=1
    # while i<=no:
    #     yield i
    #     i+=1

gen=naturalnum(100)
print(type(gen))
for i in gen:
    print(i)
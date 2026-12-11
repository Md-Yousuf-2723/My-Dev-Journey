import dis

def fun(n):
    print(n)

n = "Let's see the bytecode"
fun(n)
dis.dis(fun)
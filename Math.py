a, b = 0, 1
while a < 1000000000:
    print(a, sep=",")
    a, b = b, a + b

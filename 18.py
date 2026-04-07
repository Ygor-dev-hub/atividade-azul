#neutro,par ou inpar
num_1=int(input("digite um numero:"))

if num_1 == 0:
    print(num_1,"e neutro")

elif num_1 % 2 == 0:
    if num_1 > 0:
        print(num_1,"e par e positivo")
    else:
        print(num_1,"e par e negativo")

else:
    if num_1 > 0:
        print(num_1,"e inpar positivo")
    else:
        print(num_1,"inpar negativo")

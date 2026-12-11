num = int(input("Ingresa un número: "))
multiplicar = 0
for j in range(1,num+1):
    for i in range(1, 11):
        resultado = j * i
        print(f"{j} x {i} = {resultado}")

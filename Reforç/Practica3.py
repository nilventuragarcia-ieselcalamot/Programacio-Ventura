def anti_texto(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: introduce un número entero válido.")

num_inicial = anti_texto("Número inicial: ")  
num_final = anti_texto("Número final: ")  
print("Múltiples de 3 trobats: ")
for i in range(num_inicial, num_final + 1):
    if (i % 3 == 0) and (i != 0):
        print(i)

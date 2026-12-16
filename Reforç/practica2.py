numeros = [12, 5, 5, 20, 33, 8, 14, 9]
suma_parells = 0
compatador_senars = 0
for i in numeros:
    if i % 2 == 0:
        print("Parell trobat: ", i)
        suma_parells += i
    else:
        compatador_senars += 1
print("La suma dels nombres parells és: ", suma_parells)
print("El nombre de nombres senars és: ", compatador_senars)

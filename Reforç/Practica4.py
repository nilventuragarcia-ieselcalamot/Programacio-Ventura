def anti_texto(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: introduce un número entero válido.")

import random
numero_aleatorio = random.randint(1, 10)
answer = None
intents = 4
while (answer != numero_aleatorio) and (intents != 0):
    intents = intents - 1
    answer = anti_texto("Endevina el número (1-10): ")
    if answer < numero_aleatorio:
        print("És més gran.")
    elif answer > numero_aleatorio:
        print("És més petit.")
    
if intents == 0:
    print("Has esgotat els intents. El número era el ", numero_aleatorio)
else:
    print("Enhorabona! L'has encertat!")
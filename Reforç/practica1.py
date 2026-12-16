def anti_texto(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: introduce un número entero válido.")



nom = input("Introdueix el teu nom: ")
n_entrades = anti_texto("Introdueix el nombre d'entrades que vols comprar: ")
preu_entrada = anti_texto("Introdueix el preu de l'entrada: ")
fet = False
while not fet:
    if n_entrades <= 0:
        print("El nombre d'entrades ha de ser positiu.")
        n_entrades = anti_texto("Introdueix el nombre d'entrades que vols comprar: ")
    else:
        if preu_entrada <= 0:
            print("El preu de l'entrada ha de ser positiu.")
            preu_entrada = anti_texto("Introdueix el preu de l'entrada: ")
        else:
            if n_entrades > 5:
                preu_total = (n_entrades * preu_entrada) - 5
                fet = True
                print("descompte de 5€ aplicat")
            else:
                preu_total = n_entrades * preu_entrada
                fet = True
                print("No s'aplica cap descompte")
print("Hola", nom, ", el preu total de les entrades és: ", preu_total, "€")
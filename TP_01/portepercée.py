#portepercée.py
#e=3-0,005*v
#v=8*e
#calcul_e(v)
#calcul_v(e)
#temps_pour_percer
#epaisseur_inviolable 

# Fonction 1 : calcule e à partir de v
def calcul_e(v):
    return 3 - 0.005 * v

# Fonction 2 : calcule v à partir de e
def calcul_v(e):
    return 8 * e

# Fonction 3 : calcule le temps pour percer une porte de 3 cm d'épaisseur
def temps_pour_3cm():
    return temps_pour_percer(epaisseur_totale=3)

# Fonction principale : calcule le temps pour percer une épaisseur donnée
def temps_pour_percer(epaisseur_totale=70):
    temps = 0          # compteur en secondes
    epaisseur = 0      # cumul de métal percé
    v = 0              # volume fondu cumulé

    while epaisseur < epaisseur_totale:
        e = calcul_e(v)   # épaisseur percée cette seconde
        if e < 0.001:     # on arrête si on perce presque plus du tout
            break
        epaisseur += e    # on ajoute à la profondeur totale
        v += calcul_v(e)  # on accumule le volume fondu
        temps += 1        # 1 seconde de plus
    
    return temps

# Fonction 4 : trouver l'épaisseur inviolable
def epaisseur_inviolable():
    v = 0
    e = calcul_e(v)
    total = 0

    while e > 0.001:  # tant qu'on perce encore un peu
        total += e
        v += calcul_v(e)  # accumulation du volume
        e = calcul_e(v)
    
    return total

def main():
    #Temps pour percer 3 cm
    temps_3cm = temps_pour_3cm()
    print(f"Temps pour percer 3 cm : {temps_3cm} secondes")

    #Temps pour percer 70 cm
    temps_70cm = temps_pour_percer(70)
    print(f"Temps pour percer 70 cm : {temps_70cm} secondes")

    #Épaisseur minimale d'une porte inviolable
    epaisseur_inv = epaisseur_inviolable()
    print(f"Épaisseur minimale d'une porte inviolable : {epaisseur_inv:.2f} cm")
    
if __name__ == "__main__":
    main()
    
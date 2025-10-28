from pathlib import Path

def lire_fichier(nom_fichier):
    """Lit le fichier et retourne une liste contenant toutes les lignes non vides"""
    with open(nom_fichier, 'r', encoding='utf-8') as f:
        return [ligne.strip() for ligne in f if ligne.strip()]


def extraire_image(lignes, ligne_debut, colonne_debut):
    """
    
    """
    image = []
    
    # Parcours en sautant une ligne sur deux (pas de 2)
    for num_ligne in range(ligne_debut, len(lignes), 2):
        ligne_actuelle = lignes[num_ligne]
        nouvelle_ligne = ""
        
        # Parcours en sautant un caractère sur deux (pas de 2)
        for num_colonne in range(colonne_debut, len(ligne_actuelle), 2):
            nouvelle_ligne += ligne_actuelle[num_colonne]
        
        if nouvelle_ligne:
            image.append(nouvelle_ligne)
    
    return image


def sauvegarder_image(nom_fichier, image):
    #Écrit une image (liste de chaînes) dans un fichier text
    with open(nom_fichier, 'w', encoding='utf-8') as f:
        for ligne in image:
            f.write(ligne + '\n')


def main():

    #recupere le repertoire du script
    root_dir = Path(__file__).resolve().parent

    # '/Users/quentin/Downloads/mystère_ascii.txt'
    pathFichier = root_dir / 'mystère_ascii.txt'

    # Lecture du fichier source
    lignes = lire_fichier(pathFichier)
    
    # Extraction des 4 images par combinaisons de parité
    print("Extraction des images en cours...")
    
    image1 = extraire_image(lignes, 0, 0)  # lignes paires, colonnes paires
    image2 = extraire_image(lignes, 0, 1)  # lignes paires, colonnes impaires  
    image3 = extraire_image(lignes, 1, 0)  # lignes impaires, colonnes paires
    image4 = extraire_image(lignes, 1, 1)  # lignes impaires, colonnes impaires

    # Sauvegarde dans des fichiers séparés
   
    sauvegarder_image(root_dir / 'image1.txt', image1)
    sauvegarder_image(root_dir / 'image2.txt', image2)
    sauvegarder_image(root_dir / 'image3.txt', image3)
    sauvegarder_image(root_dir / 'image4.txt', image4)

    print("Extraction terminée !")
    print("Fichiers créés : image1.txt, image2.txt, image3.txt, image4.txt")
    print("Conseil : utilisez une police à chasse fixe (Courier) pour visualiser correctement les images ASCII")


if __name__ == '__main__':
    main()#_#_#_  → Image1: ### (colonnes paires, lignes paires)
    #wxwxwx  → Image2: ___ (colonnes impaires, lignes paires)
    #ftftft  → Image3: www (colonnes paires, lignes imp
    #@¤@¤@¤  → Image4: xxx (colonnes impaires, lignes impaires)
#--- IGNORE ---


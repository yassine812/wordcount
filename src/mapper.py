#!/usr/bin/env python3

import sys
import re

def read_input(file):
    for line in file:
        # Divise la ligne en mots
        yield line.strip().split()

def main():
    # Entrée depuis STDIN (fichier d'entrée pour le mapper)
    data = read_input(sys.stdin)
    
    # Traitement de chaque mot
    for words in data:
        for word in words:
            # Nettoyage du mot (suppression de la ponctuation et mise en minuscules)
            word = re.sub(r'[^\w\s]', '', word).lower()
            if word:  # Ne pas traiter les chaînes vides
                # Écrire le résultat sur STDOUT (entrée pour le reducer)
                # Format: mot\t1
                print(f"{word}\t1")

if __name__ == "__main__":
    main()

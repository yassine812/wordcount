#!/usr/bin/env python3

import os
import sys
from collections import defaultdict

def mapper(line):
    """Fonction qui implémente la logique du mapper"""
    words = line.strip().split()
    for word in words:
        # Nettoyer le mot (supprimer la ponctuation, mettre en minuscules)
        word = ''.join(c.lower() for c in word if c.isalnum())
        if word:  # Ne pas traiter les chaînes vides
            yield (word, 1)

def reducer(mapped_values):
    """Fonction qui implémente la logique du reducer"""
    word_count = defaultdict(int)
    for word, count in mapped_values:
        word_count[word] += count
    return sorted(word_count.items())  # Trier par mot

def run_wordcount(input_file, output_file):
    """
    Exécute le comptage de mots en utilisant le modèle MapReduce
    """
    # Étape 1: Lire le fichier d'entrée et appliquer le mapper
    print("Exécution du mapper...")
    mapped_values = []
    
    with open(input_file, 'r', encoding='utf-8') as f:
        for line in f:
            mapped_values.extend(mapper(line))
    
    # Trier les résultats du mapper par clé (mot)
    mapped_values.sort(key=lambda x: x[0])
    
    # Étape 2: Appliquer le reducer
    print("Exécution du reducer...")
    reduced_values = reducer(mapped_values)
    
    # Écrire les résultats dans le fichier de sortie
    with open(output_file, 'w', encoding='utf-8') as f:
        for word, count in reduced_values:
            f.write(f"{word}\t{count}\n")
    
    # Afficher les résultats
    print(f"\nJob terminé avec succès! Résultats dans {output_file}")
    print("\nRésultats du comptage de mots:")
    print("-" * 50)
    for word, count in reduced_values:
        print(f"{word}: {count}")

if __name__ == "__main__":
    # Vérifier les arguments
    if len(sys.argv) != 3:
        print("Utilisation: python run_simple.py <fichier_entree> <fichier_sortie>")
        print("Exemple: python run_simple.py input/sample.txt output/result.txt")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    # Créer le répertoire de sortie s'il n'existe pas
    output_dir = os.path.dirname(output_file)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    run_wordcount(input_file, output_file)

#!/usr/bin/env python3

import sys
from itertools import groupby
from operator import itemgetter

def read_mapper_output(file, separator='\t'):
    for line in file:
        yield line.strip().split(separator, 1)

def main():
    # Entrée depuis STDIN (sortie du mapper)
    data = read_mapper_output(sys.stdin, separator='\t')
    
    # Grouper les paires clé-valeur par clé (mot)
    for current_word, group in groupby(data, itemgetter(0)):
        try:
            # Compter le nombre d'occurrences de chaque mot
            total_count = sum(int(count) for _, count in group)
            # Écrire le résultat sur STDOUT
            print(f"{current_word}\t{total_count}")
        except ValueError:
            # Gérer les erreurs de comptage
            continue

if __name__ == "__main__":
    main()

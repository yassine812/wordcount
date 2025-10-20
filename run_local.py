#!/usr/bin/env python3

import os
import sys
import subprocess
import tempfile
from pathlib import Path

def run_mapreduce(input_file, output_file):
    """
    Exécute le job MapReduce localement
    """
    # Vérifier que les fichiers existent
    if not os.path.exists(input_file):
        print(f"Erreur: Le fichier d'entrée {input_file} n'existe pas.")
        sys.exit(1)
    
    # Créer le répertoire de sortie s'il n'existe pas
    output_dir = os.path.dirname(output_file)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Chemin vers les scripts
    mapper_path = os.path.join('src', 'mapper.py')
    reducer_path = os.path.join('src', 'reducer.py')
    
    # Chemin complet vers Python
    python_path = r'C:\Users\zerni\AppData\Local\Programs\Python\Python313\python.exe'
    
    # Fichier temporaire pour stocker la sortie du mapper
    temp_path = None
    
    try:
        # Créer un fichier temporaire
        with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as temp_file:
            temp_path = temp_file.name
        
        # Étape 1: Exécuter le mapper
        print("Exécution du mapper...")
        mapper_output = []
        
        # Lire le fichier d'entrée et traiter chaque ligne avec le mapper
        with open(input_file, 'r', encoding='utf-8') as infile:
            for line in infile:
                # Appeler le mapper pour chaque ligne
                process = subprocess.Popen(
                    [python_path, mapper_path],
                    stdin=subprocess.PIPE,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    encoding='utf-8'
                )
                
                # Envoyer la ligne au mapper et récupérer la sortie
                stdout, stderr = process.communicate(input=line)
                
                if process.returncode != 0:
                    print(f"Erreur dans le mapper: {stderr}")
                    sys.exit(1)
                
                # Traiter la sortie du mapper
                for output_line in stdout.splitlines():
                    if output_line.strip():
                        try:
                            key, value = output_line.strip().split('\t', 1)
                            mapper_output.append((key, value))
                        except ValueError:
                            print(f"Avertissement: Impossible de traiter la sortie du mapper: {output_line}")
        
        # Trier la sortie du mapper par clé
        mapper_output.sort(key=lambda x: x[0])
        
        # Écrire la sortie triée dans le fichier temporaire
        with open(temp_path, 'w', encoding='utf-8') as temp_file:
            for key, value in mapper_output:
                temp_file.write(f"{key}\t{value}\n")
        
        # Étape 2: Exécuter le reducer
        print("Exécution du reducer...")
        with open(temp_path, 'r', encoding='utf-8') as infile, \
             open(output_file, 'w', encoding='utf-8') as outfile:
            
            # Appeler le reducer avec l'entrée triée
            process = subprocess.Popen(
                [python_path, reducer_path],
                stdin=infile,
                stdout=outfile,
                stderr=subprocess.PIPE,
                text=True,
                encoding='utf-8'
            )
            
            # Attendre la fin du processus
            _, stderr = process.communicate()
            
            if process.returncode != 0:
                print(f"Erreur dans le reducer: {stderr}")
                sys.exit(1)
        
        # Afficher les résultats
        print(f"\nJob terminé avec succès! Résultats dans {output_file}")
        print("\nRésultats du comptage de mots:")
        print("-" * 50)
        
        try:
            with open(output_file, 'r', encoding='utf-8') as f:
                for line in f:
                    print(line.strip())
        except FileNotFoundError:
            print("Aucun résultat à afficher (fichier de sortie non créé)")
    
    except Exception as e:
        print(f"\nErreur lors de l'exécution du job MapReduce: {e}")
        sys.exit(1)
    
    finally:
        # Nettoyer le fichier temporaire
        if temp_path and os.path.exists(temp_path):
            try:
                os.unlink(temp_path)
            except OSError as e:
                print(f"Avertissement: Impossible de supprimer le fichier temporaire: {e}")

if __name__ == "__main__":
    # Vérifier les arguments
    if len(sys.argv) != 3:
        print("Utilisation: python run_local.py <fichier_entree> <fichier_sortie>")
        print("Exemple: python run_local.py input/sample.txt output/result.txt")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    run_mapreduce(input_file, output_file)

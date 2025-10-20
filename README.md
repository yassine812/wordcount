# WordCount avec MapReduce en Python

Ce projet implémente un compteur de mots (WordCount) en utilisant le modèle de programmation MapReduce avec Python. C'est un exemple classique pour apprendre à traiter des données avec MapReduce.

## Structure du projet

```
wordcount/
├── input/                  # Dossier contenant les fichiers d'entrée
│   └── sample.txt          # Exemple de fichier texte
├── src/                    # Code source
│   ├── mapper.py           # Script Mapper
│   └── reducer.py          # Script Reducer
├── run_local.py            # Script pour exécuter localement
└── README.md               # Ce fichier
```

## Prérequis

- Python 3.6 ou supérieur
- Un système d'exploitation compatible (Windows, Linux, macOS)

## Comment exécuter

1. Placez vos fichiers texte dans le dossier `input/` ou spécifiez le chemin vers votre fichier d'entrée.

2. Exécutez le script `run_local.py` avec les chemins d'entrée et de sortie :

   ```bash
   python run_local.py input/sample.txt output/result.txt
   ```

   Cela va :
   - Lire le fichier d'entrée
   - Exécuter le mapper et le reducer
   - Afficher les résultats dans la console
   - Sauvegarder les résultats dans le fichier de sortie spécifié

## Comment ça fonctionne

1. **Mapper** (`mapper.py`) :
   - Lit l'entrée ligne par ligne
   - Découpe chaque ligne en mots
   - Émet des paires clé-valeur sous la forme `(mot, 1)`

2. **Shuffle & Sort** (géré par le système) :
   - Groupe toutes les valeurs associées à la même clé

3. **Reducer** (`reducer.py`) :
   - Reçoit des paires `(mot, [1, 1, ...])`
   - Compte le nombre d'occurrences de chaque mot
   - Émet des paires `(mot, total)`

## Exécution sur un cluster Hadoop

Pour exécuter ce job sur un cluster Hadoop, utilisez la commande suivante :

```bash
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
    -files src/mapper.py,src/reducer.py \
    -mapper "python3 mapper.py" \
    -reducer "python3 reducer.py" \
    -input /chemin/vers/input \
    -output /chemon/vers/output
```

## Personnalisation

- Pour traiter des fichiers avec un format différent, modifiez la fonction `read_input` dans `mapper.py`
- Pour modifier la logique de comptage, ajustez la fonction `main` dans `reducer.py`

## Licence

Ce projet est sous licence MIT. N'hésitez pas à l'utiliser comme point de départ pour vos propres implémentations MapReduce.

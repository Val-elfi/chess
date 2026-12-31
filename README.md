# Études d'ouvertures pour Lichess

Quatre études prêtes à importer dans [Lichess](https://lichess.org/), un chapitre par ligne, avec variantes, pièges et commentaires en français (flèches et cases colorées incluses).

| Fichier | Ouverture | Camp | Chapitres |
|---|---|---|---|
| [`etudes/scandinave-noirs.pgn`](etudes/scandinave-noirs.pgn) | Défense Scandinave (2...Qxd5 3.Nc3 Qa5, plus 3...Qd6, 3...Qd8, 2...Nf6) | Noirs | 31 |
| [`etudes/londonienne-blancs.pgn`](etudes/londonienne-blancs.pgn) | Système de Londres (1.d4 + 2.Bf4) | Blancs | 23 |
| [`etudes/gambit-dame-blancs.pgn`](etudes/gambit-dame-blancs.pgn) | Gambit Dame (1.d4 d5 2.c4) : Refusé, Slave, Accepté, Albin, Chigorine, Baltique... | Blancs | 21 |
| [`etudes/anti-fianchetto-blancs.pgn`](etudes/anti-fianchetto-blancs.pgn) | Contre les fianchettos : Attaque Barry, Attaque des 150 (Est-Indienne, Pirc, Moderne, Hollandaise) | Blancs | 16 |

Le Gambit Dame et l'Anti-fianchetto forment un répertoire complet en 1.d4 : après 1.d4 Nf6 2.Nf3 g6, on passe de la première étude à la seconde avec 3.Nc3.

Les fichiers `.pgn` sont de simples fichiers texte : on peut les ouvrir avec n'importe quel éditeur et copier leur contenu.

Chaque chapitre contient les tags `ChapterName` (nom du chapitre) et `Orientation` (côté de l'échiquier) que Lichess lit à l'import.

---

## Importer une étude sur Lichess

1. Connecte-toi sur <https://lichess.org/>.
2. Dans le menu du haut, clique sur **APPRENDRE → Étudier**.
3. Dans la colonne de gauche, choisis **Mes études**, puis clique sur le bouton **+** (créer une étude).
4. Dans la fenêtre **Créer une étude** :
   - **Nom** : par exemple `Scandinave (Noirs)` ou `Système de Londres (Blancs)` ;
   - **Visibilité** : `Privée` ou `Non répertorié` selon ton choix ;
   - laisse les autres réglages par défaut, puis clique sur **COMMENCER**.
5. L'étude s'ouvre avec un **Chapitre 1** vide. Clique sur **+ Ajouter un chapitre** (sous la liste des chapitres) pour ouvrir la fenêtre **Nouveau chapitre**.
6. Choisis l'onglet **PGN**, puis :
   - soit colle tout le contenu du fichier `.pgn` dans la zone « Collez des parties en format PGN ici » ;
   - soit clique sur **Choisir un fichier** et sélectionne le fichier `.pgn`.
7. Laisse **Variante** et **Orientation** sur `Automatique` : l'orientation vient du tag `Orientation` de chaque chapitre. Laisse **Mode analyse** sur `Analyse normale`.
8. Clique sur **CRÉER UN CHAPITRE**. Lichess crée **un chapitre par partie** du fichier (31 pour la Scandinave, 23 pour la Londonienne, 21 pour le Gambit Dame, 16 pour l'Anti-fianchetto).
9. Supprime le **Chapitre 1** vide du départ : roue dentée ⚙ du chapitre → **Supprimer**.

Recommence depuis l'étape 3 pour chaque autre fichier : il faut une étude par fichier.

> Limite Lichess : 64 chapitres par étude. Tous les fichiers sont en dessous de cette limite, même avec le chapitre vide créé au départ.

---

## Tests

### 1. Tests manuels sur Lichess (après l'import)

Pour chaque étude, vérifier :

- [ ] le **nombre de chapitres** : 31 (Scandinave), 23 (Londonienne), 21 (Gambit Dame) ou 16 (Anti-fianchetto), plus le Chapitre 1 vide s'il n'a pas été supprimé ;
- [ ] les **noms** : `01 - Introduction ...`, `02 - Vue d'ensemble ...`, et ainsi de suite, dans l'ordre ;
- [ ] l'**orientation** : la Scandinave s'affiche côté Noirs, les trois autres études côté Blancs ;
- [ ] les **variantes** : dans un chapitre comme `03 - 3...Qa5 : ligne principale` (Scandinave) ou `06 - 2...c5 3.e3 Nc6` (Londonienne), les sous-variantes apparaissent entre parenthèses dans la liste des coups et peuvent être parcourues ;
- [ ] les **commentaires** s'affichent sous les coups, en français ;
- [ ] les **flèches et cases colorées** apparaissent sur l'échiquier (par exemple au coup 3...Qa5 du chapitre 01 de la Scandinave, ou au coup 2.Bf4 du chapitre 01 de la Londonienne) ;
- [ ] les **annotations** `!`, `?`, `??`, `?!` s'affichent à côté des coups dans les chapitres de pièges ;
- [ ] le **mat** du chapitre `17 - 1...e5 (Englund)` de la Londonienne s'affiche bien (`Qc1#`) ;
- [ ] la **sous-promotion** `fxg1=N+` du chapitre `16 - Piège à éviter : le piège de Lasker` du Gambit Dame s'affiche bien (un Cavalier apparaît en g1).

### 2. Tests automatiques (Python)

Ils vérifient que les fichiers sont valides avant de les importer :

- tous les coups sont **légaux**, y compris dans les variantes ;
- le nombre de chapitres est le bon et reste sous la limite de 64 ;
- chaque fichier `.pgn` du dossier `etudes/` est bien couvert par les tests ;
- chaque chapitre a un nom unique, numéroté dans l'ordre ;
- l'orientation est correcte ;
- les flèches `[%cal ...]` et cases `[%csl ...]` sont bien formées ;
- les accolades des commentaires sont équilibrées.

Installation et lancement :

```bash
pip install -r requirements.txt
```

```bash
python -m pytest -v
```

Les mêmes tests tournent automatiquement sur GitHub à chaque push (onglet **Actions**, workflow `Tests des études PGN`).

### 3. Analyse avec Stockfish (facultatif)

Le script `outils/analyse_stockfish.py` fait jouer Stockfish sur chaque coup de chaque variante. Il signale les coups qui perdent plus de 1,2 pion sans être annotés `?`, `??` ou `?!`, et affiche l'évaluation à la fin de chaque ligne.

```bash
sudo apt install stockfish
```

```bash
python outils/analyse_stockfish.py etudes/scandinave-noirs.pgn 16
```

```bash
python outils/analyse_stockfish.py etudes/londonienne-blancs.pgn 16
```

```bash
python outils/analyse_stockfish.py etudes/gambit-dame-blancs.pgn 16
```

```bash
python outils/analyse_stockfish.py etudes/anti-fianchetto-blancs.pgn 16
```

Le second argument est la profondeur d'analyse (16 par défaut ; plus haut = plus précis mais plus lent). Si Stockfish n'est pas dans le `PATH`, indique son chemin avec la variable d'environnement `STOCKFISH`.

Les quelques alertes restantes sont voulues : ce sont des coups jouables mais pas les meilleurs pour le moteur, signalés dans les commentaires (par exemple la version « solide » 7.Qc1 au lieu de la tactique 7.Qxf5! dans la Londonienne, ou un gambit comme 2.d4 contre la Scandinave).

---

## Structure

```
etudes/                  les études au format PGN
tests/test_etudes.py     tests automatiques (pytest)
outils/analyse_stockfish.py   analyse des lignes avec Stockfish
.github/workflows/       exécution des tests sur GitHub
```

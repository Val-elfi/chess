"""Analyse des études avec Stockfish : signale les coups qui perdent beaucoup
sans être annotés « ? », « ?? » ou « ?! », et affiche l'évaluation de fin de chaque ligne.

Usage :  python outils/analyse_stockfish.py etudes/scandinave-noirs.pgn [profondeur]
Prérequis : Stockfish installé (ex. `sudo apt install stockfish`) ; chemin modifiable
avec la variable d'environnement STOCKFISH.
"""
import os
import shutil
import sys

import chess
import chess.engine
import chess.pgn

SEUIL = 120  # perte en centipions à partir de laquelle un coup est signalé
MAUVAIS = {chess.pgn.NAG_MISTAKE, chess.pgn.NAG_BLUNDER, chess.pgn.NAG_DUBIOUS_MOVE}


def main():
    chemin = sys.argv[1]
    profondeur = int(sys.argv[2]) if len(sys.argv) > 2 else 16
    moteur_path = os.environ.get("STOCKFISH") or shutil.which("stockfish") or "/usr/games/stockfish"
    moteur = chess.engine.SimpleEngine.popen_uci(moteur_path)
    cache = {}

    def evaluer(board):
        cle = board.fen()
        if cle not in cache:
            if board.is_checkmate():
                cache[cle] = -100000
            else:
                score = moteur.analyse(board, chess.engine.Limit(depth=profondeur))["score"]
                cache[cle] = score.pov(board.turn).score(mate_score=100000)
        return cache[cle]

    alertes = 0
    with open(chemin, encoding="utf-8") as f:
        while (partie := chess.pgn.read_game(f)) is not None:
            print(f"\n== {partie.headers.get('ChapterName')}")
            pile = [partie]
            while pile:
                noeud = pile.pop()
                for enfant in noeud.variations:
                    avant = noeud.board()
                    perte = evaluer(avant) + evaluer(enfant.board())
                    if perte >= SEUIL and not (enfant.nags & MAUVAIS):
                        alertes += 1
                        num = f"{avant.fullmove_number}{'.' if avant.turn else '...'}"
                        print(f"  ALERTE perte {perte} cp : {num}{enfant.san()}")
                    if not enfant.variations:
                        fin = enfant.board()
                        ev = evaluer(fin) * (1 if fin.turn else -1) / 100
                        print(f"  fin de ligne {ev:+.2f} après {enfant.san()}")
                    pile.append(enfant)
    moteur.quit()
    print(f"\n{alertes} alerte(s).")


if __name__ == "__main__":
    main()

"""Tests automatiques des études PGN destinées à Lichess.

Lancer :  python -m pytest -v
"""
import re
from pathlib import Path

import chess
import chess.pgn
import pytest

ETUDES = Path(__file__).resolve().parent.parent / "etudes"

# fichier -> (nombre de chapitres attendu, orientation attendue)
ATTENDU = {
    "scandinave-noirs.pgn": (31, "black"),
    "londonienne-blancs.pgn": (23, "white"),
    "gambit-dame-blancs.pgn": (21, "white"),
    "anti-fianchetto-blancs.pgn": (16, "white"),
}

LIMITE_LICHESS = 64  # nombre maximal de chapitres dans une étude Lichess
FLECHE = re.compile(r"^[GRYB][a-h][1-8][a-h][1-8]$")
CASE = re.compile(r"^[GRYB][a-h][1-8]$")


def lire_chapitres(nom):
    chapitres = []
    with open(ETUDES / nom, encoding="utf-8") as f:
        while (partie := chess.pgn.read_game(f)) is not None:
            chapitres.append(partie)
    return chapitres


def tous_les_noeuds(partie):
    pile = [partie]
    while pile:
        noeud = pile.pop()
        yield noeud
        pile.extend(noeud.variations)


@pytest.fixture(params=sorted(ATTENDU), scope="module")
def etude(request):
    return request.param, lire_chapitres(request.param)


def test_nombre_de_chapitres(etude):
    nom, chapitres = etude
    attendu, _ = ATTENDU[nom]
    assert len(chapitres) == attendu
    # +1 pour le « Chapitre 1 » vide que Lichess crée avec l'étude
    assert len(chapitres) + 1 <= LIMITE_LICHESS


def test_coups_legaux(etude):
    """python-chess note dans `errors` tout coup illégal ou illisible."""
    _, chapitres = etude
    for partie in chapitres:
        assert partie.errors == [], (partie.headers.get("ChapterName"), partie.errors)
        assert partie.next() is not None, "chapitre sans aucun coup"


def test_noms_de_chapitres(etude):
    _, chapitres = etude
    noms = [p.headers.get("ChapterName", "") for p in chapitres]
    assert all(noms), "chaque chapitre doit avoir un tag ChapterName"
    assert len(set(noms)) == len(noms), "noms de chapitres en double"
    numeros = [int(n.split(" ")[0]) for n in noms]
    assert numeros == list(range(1, len(noms) + 1)), "numérotation 01, 02, ... attendue"


def test_orientation(etude):
    nom, chapitres = etude
    _, orientation = ATTENDU[nom]
    for p in chapitres:
        assert p.headers.get("Orientation") == orientation, p.headers.get("ChapterName")


def test_fleches_et_cases(etude):
    """Les annotations [%cal ...] (flèches) et [%csl ...] (cases) doivent être bien formées."""
    nom, chapitres = etude
    texte = (ETUDES / nom).read_text(encoding="utf-8")
    for bloc in re.findall(r"\[%cal ([^\]]*)\]", texte):
        for f in bloc.split(","):
            assert FLECHE.match(f.strip()), f
    for bloc in re.findall(r"\[%csl ([^\]]*)\]", texte):
        for c in bloc.split(","):
            assert CASE.match(c.strip()), c
    # python-chess doit aussi les reconnaître comme des flèches
    nb_fleches = sum(len(n.arrows()) for p in chapitres for n in tous_les_noeuds(p))
    assert nb_fleches > 0


def test_accolades_equilibrees(etude):
    nom, _ = etude
    texte = (ETUDES / nom).read_text(encoding="utf-8")
    assert texte.count("{") == texte.count("}")


def test_toutes_les_etudes_sont_testees():
    presents = {p.name for p in ETUDES.glob("*.pgn")}
    assert presents == set(ATTENDU), "ajoutez chaque nouvelle étude au dictionnaire ATTENDU"

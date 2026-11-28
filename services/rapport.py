import csv
from data_access.database import get_games, get_sessies


def maak_rapport():
    """Geeft per game een lijst terug: naam, aantal sessies, totaal minuten, winstpercentage."""
    sessies = get_sessies()
    rapport = []
    for game in get_games():
        aantal = 0
        totaal_minuten = 0
        gewonnen = 0
        for sessie in sessies:
            if sessie.game_id == game.id:
                aantal += 1
                totaal_minuten += sessie.minuten
                if sessie.gewonnen:
                    gewonnen += 1
        if aantal > 0:
            winpercentage = round(gewonnen / aantal * 100)
        else:
            winpercentage = 0
        rapport.append([game.naam, aantal, totaal_minuten, winpercentage])
    return rapport


def exporteer_csv(bestandsnaam):
    """Schrijft het rapport weg naar een csv-bestand."""
    header = ["Game", "Aantal sessies", "Totaal minuten", "Winpercentage"]
    with open(bestandsnaam, "w", newline="") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(header)
        for rij in maak_rapport():
            writer.writerow(rij)

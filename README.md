# Game Tracker

## Doel
Game Tracker is een command line applicatie waarmee ik mijn speelsessies van
League of Legends en Fortnite bijhoud. Per sessie bewaar ik de datum, hoelang
ik gespeeld heb en of ik gewonnen heb. Zo krijg ik inzicht in mijn speeltijd
en mijn winpercentage per game.

## Gerealiseerde functionaliteiten
- Games tonen
- Sessies tonen
- Een nieuwe sessie toevoegen
- Een bestaande sessie wijzigen (minuten en resultaat)
- Een rapport per game exporteren naar een csv-bestand
  (aantal sessies, totaal aantal minuten en winpercentage)

## Installatie en gebruik
1. Kloon de repository:
   ```
   git clone https://github.com/ImadBoyZz/game-tracker-SchoolTaak-.git
   cd game-tracker-SchoolTaak-
   ```
2. Maak een virtuele omgeving en activeer ze:
   ```
   python -m venv .venv
   ```
   - Windows: `.venv\Scripts\activate`
   - Mac/Linux: `source .venv/bin/activate`
3. Installeer de benodigde packages:
   ```
   pip install -r requirements.txt
   ```
4. Maak het instellingsbestand aan door `.env.example` te kopiëren naar `.env`:
   - Windows: `copy .env.example .env`
   - Mac/Linux: `cp .env.example .env`

   Pas indien nodig het pad naar de database aan (zie hieronder).
5. Maak de database aan met voorbeeldgegevens:
   ```
   python init_db.py
   ```
6. Start de applicatie:
   ```
   python main.py
   ```

## Instellingsbestand
De locatie van de database staat in het bestand `.env`. Dit bestand zit niet
in git. Een voorbeeld vind je in `.env.example`:
```
DB_PATH=data/game_tracker.db
```

| Variabele | Betekenis |
|---|---|
| DB_PATH | Pad naar het SQLite-databasebestand |

## Databasestructuur
De applicatie gebruikt een SQLite-database met twee tabellen:

**games**
| Kolom | Type | Omschrijving |
|---|---|---|
| id | INTEGER | Primaire sleutel |
| naam | TEXT | Naam van de game |
| genre | TEXT | Genre van de game |

**sessies**
| Kolom | Type | Omschrijving |
|---|---|---|
| id | INTEGER | Primaire sleutel |
| game_id | INTEGER | Verwijst naar `games.id` |
| datum | TEXT | Datum van de sessie (JJJJ-MM-DD) |
| minuten | INTEGER | Speelduur in minuten |
| gewonnen | INTEGER | 1 = gewonnen, 0 = verloren |

## Projectstructuur
```
game-tracker/
├── main.py              startpunt van de applicatie
├── init_db.py           maakt de database met voorbeeldgegevens
├── config.py            leest de instellingen uit .env
├── domain/              domeinklassen (Game, Sessie)
├── data_access/         databasetoegang (SQL)
├── services/            rapportering (csv-export)
├── ui/                  menu in de terminal
├── data/                locatie van de database
├── requirements.txt
└── .env.example
```
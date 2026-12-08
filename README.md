# Training Tracker på Raspberry Pi

Bruk Raspberry Pi OS med Python 3.9 eller nyere. Åpne en terminal på
Raspberry Pi-en og hent prosjektet fra GitHub.

```sh
sudo apt update
sudo apt install -y git python3-venv
git clone https://github.com/Aldinoyx/training-tracker.git
cd training-tracker/training-tracker
```

Hvis du allerede har hentet prosjektet, åpner du mappen med `app.py`.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

Åpne http://127.0.0.1:5001 i nettleseren på Raspberry Pi-en.
La terminalen stå åpen mens du bruker appen. Trykk Ctrl+C for å stoppe
den. Neste gang trenger du bare å kjøre `.venv/bin/python app.py`.

Treningsøktene lagres i `data/training_tracker.sqlite3`. Stopp appen
før du kopierer filen som sikkerhetskopi.

## Fra mobil eller PC på samme Wi-Fi

Start appen med `TRACKER_HOST=0.0.0.0 .venv/bin/python app.py`.
Kjør `hostname -I` på Pi-en for å finne IP-adressen. Hvis adressen
for eksempel er 192.168.1.42, åpner du http://192.168.1.42:5001 på mobilen.

Bruk dette på et privat nett du stoler på. Appen har ingen aktiv
innlogging, så alle som kan åpne den, kan også endre treningsloggen.

## Hvis du allerede har økter i MariaDB

Du kan bruke den eksisterende databasen direkte. Databasen må ha tabellen
`treningslogg` med kolonnene `id`, `trening` og `minutter`. Sett
`TRACKER_DB_HOST`, `TRACKER_DB_USER` og `TRACKER_DB_PASSWORD` som
miljøvariabler før du starter appen. Standardene for `TRACKER_DB_NAME`
og `TRACKER_DB_PORT` er henholdsvis `training_tracker` og `3306`.
Standardoppsettet med SQLite starter med en tom treningslogg.

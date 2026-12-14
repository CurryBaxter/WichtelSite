# Familienwichteln 2026

Wähle deinen eigenen Namen und tippe auf **Wichtellos ziehen**. Mit **Ergebnis verbergen** gibst du das Gerät an die nächste Person weiter. Beim nächsten Ziehen mit deinem Namen erscheint dasselbe Los. Alle mit Zugriff auf die App können jeden Namen auswählen. Teile sie deshalb nur mit eurer Runde.

Alle acht Personen beschenken jeweils genau eine andere Person und erhalten jeweils ein Geschenk. Susi und Antonia ziehen weder Lars noch Christin.

## Kostenlos auf Streamlit Community Cloud bereitstellen

1. Lade die Änderungen in dein GitHub-Repository hoch.
2. Öffne [Streamlit Community Cloud](https://share.streamlit.io/), klicke auf **Create app** und wähle dein Repository, den Branch mit der Streamlit-Version und `app.py` als Einstiegspunkt.
3. Wähle in **Advanced settings** Python 3.12. Kopiere den vollständigen Inhalt deiner lokalen Datei `.streamlit/secrets.toml` in das Feld **Secrets**. Für eine frische Projektkopie kannst du die Datei mit dem Befehl unten erzeugen.
4. Klicke auf **Deploy**. Öffne die App und teile den Link mit der Familie.

[Offizielle Anleitung zur Bereitstellung](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)

## Lokal starten

Führe die Befehle im Projektverzeichnis aus.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Erzeuge einmalig ein privates Losgeheimnis, falls in dieser Projektkopie noch keines vorliegt.

```sh
python -c 'from pathlib import Path; import secrets; p = Path(".streamlit/secrets.toml"); f = p.open("x"); print(f"WICHTEL_SEED = \"{secrets.token_hex(32)}\"", file=f); f.close()'
```

Starte die App mit `streamlit run app.py`.

## Eine neue Runde beginnen

Jahr, Namensliste und Ausschlüsse stehen in `draw.py`. Lege sie vor der ersten Ziehung fest. Dieselben Einstellungen und dasselbe Secret ergeben auch nach einem Neustart dieselben Lose. Bewahre das Secret für die gesamte Runde auf. Die alten Ziehungen in `data.json` gehören zur vorherigen Runde. Für das nächste Jahr ändere `YEAR` und passe bei Bedarf die Teilnehmerliste und die Ausschlüsse an.

# AI Agent Übungsprojekt

Dies ist ein experimentelles KI-Übungsprojekt zur Exploration von Agenten-Workflows mit der Google Gemini API. Es ist **nicht** für die allgemeine Verwendung oder den produktiven Einsatz vorgesehen.

## Überblick

Der Agent nutzt das `gemini-2.0-flash` Modell (oder aktuell konfiguriert `gemini-2.5-flash`) und verfügt über Werkzeuge (Tools), um mit dem Dateisystem zu interagieren und Python-Code auszuführen. Aktuell ist der Arbeitsbereich auf das Verzeichnis `./calculator` beschränkt.

## Funktionen (Tools)

- `get_files_info`: Listet Dateien im Arbeitsverzeichnis auf.
- `get_file_content`: Liest den Inhalt einer bestimmten Datei.
- `write_file`: Erstellt oder überschreibt Dateien.
- `run_python_file`: Führt Python-Skripte im Arbeitsverzeichnis aus.

## Installation

Dieses Projekt verwendet `uv` für die Paketverwaltung.

1.  **Abhängigkeiten installieren:**
    ```bash
    uv sync
    ```

2.  **Umgebungsvariablen konfigurieren:**
    Erstelle eine `.env` Datei im Stammverzeichnis und füge deinen Google Gemini API-Key hinzu:
    ```env
    GEMINI_API_KEY=dein_api_key_hier
    ```

## Verwendung

Das Hauptskript wird über die Kommandozeile aufgerufen und erwartet einen Prompt als Argument:

```bash
uv run main.py "Dein Auftrag an den Agenten"
```

Beispiel:
```bash
uv run main.py "Erstelle eine Python-Datei in pkg/render.py, die eine einfache Begrüßung ausgibt und führe sie aus."
```

Mit der Flag `--verbose` können detaillierte Informationen zum Token-Verbrauch und den Funktionsaufrufen angezeigt werden.

# Klassenraum-Chat

Minimal MVP eines webbasierten Klassenraum-Chats. Nachrichten werden im Arbeitsspeicher gehalten und gehen beim Neustart verloren.

## Lokale Entwicklung

```bash
pip install -r requirements.txt
python app.py
```

App läuft auf http://localhost:5000

## Deployment auf Render

1. Repo auf GitHub pushen
2. Auf [render.com](https://render.com) → **New Web Service** → Repo verbinden
3. Render erkennt `render.yaml` automatisch und setzt Build- und Start-Befehl
4. Deploy starten — die App ist nach ca. 1–2 Minuten erreichbar

## Architektur

| Komponente | Technologie |
|---|---|
| Backend | Python / Flask |
| WSGI Server | Gunicorn |
| Frontend | HTML / CSS / Vanilla JS |
| Datenhaltung | In-Memory (kein persistenter Speicher) |
| Deployment | Render Web Service (Free Tier) |

## Einschränkung

Nachrichten und Chats gehen beim Neustart oder Redeploy verloren.

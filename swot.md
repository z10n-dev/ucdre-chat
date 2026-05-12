# Schritt 7: SWOT-basierte Reflexion

| **Stärken** | **Möglichkeiten** |
|---|---|
| Minimale Architektur — vollständig deploybar ohne Datenbank | Persistenz durch Datenbank (SQLite oder PostgreSQL) nachrüsten |
| Kein Login nötig — sehr niedrige Einstiegshürde für Nutzer | WebSocket statt Polling für echte Echtzeit-Kommunikation |
| Vollständige Spezifikation (Use Cases, Anforderungen, Analyse) als Grundlage | Lehrperson-Rolle mit Moderationsfunktionen (Nachrichten löschen) |
| Lauffähiger TRL4-Prototyp in kurzer Zeit realisiert | Dateiübertragung (Bilder, Dokumente) als Erweiterung |
| Klar definierter MVP-Scope — kein Feature-Creep | PWA-Ausbau für mobile Nutzung ohne App-Store |
| Kostenlos deploybar auf Render Free Tier | Integration mit Schulverwaltungssystemen (z. B. LDAP) |
| Eindeutigkeitsvalidierungen und Längenbeschränkungen vollständig implementiert | Nachrichtensuche und Archivierung |
| Saubere Trennung von Frontend und Backend-Logik | Private Direktnachrichten zwischen Nutzern |

| **Schwächen** | **Gefahren** |
|---|---|
| Datenverlust bei jedem Neustart (In-Memory Store) | Kein Schutz gegen Namens-Spoofing (jeder kann jeden Namen wählen) |
| Polling alle 3 s ineffizient bei vielen gleichzeitigen Nutzern | Fehlende DSGVO-Konformität — keine Datenschutzerklärung, keine Einwilligung |
| Keine Authentifizierung — Identität nicht verifizierbar | Missbrauchspotenzial ohne Moderation oder Reporting-Funktion |
| Session nach Server-Neustart nicht zuverlässig (Namen-Reset) | Render Free Tier: App schläft nach 15 min Inaktivität ein |
| Single-Instance-Architektur — kein horizontales Skalieren möglich | Konkurrenz durch etablierte Tools (MS Teams, Slack, Discord) mit deutlich mehr Features |
| Keine Fehlerbehandlung bei dauerhaftem Netzwerkausfall auf Client-Seite | Kein erzwungenes HTTPS auf Free Tier — Nachrichten im Klartext übertragbar |
| Keine Paginierung bei langen Chatlisten oder Nachrichtenverläufen | XSS-Risiko bei fehlerhafter Escaping-Implementierung in zukünftigen Erweiterungen |

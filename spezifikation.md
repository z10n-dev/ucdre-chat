# Feature-Spezifikation MVP — Klassenraum-Chat

---

## F1 — Nutzerbeitritt

| | |
|---|---|
| **Zweck** | Nutzer identifiziert sich mit einem Namen, um am Chat teilzunehmen. |
| **Umsetzungsidee** | Eingabefeld beim ersten Öffnen der App. Kein Passwort, kein Account. Name wird serverseitig auf Eindeutigkeit geprüft und in der Session gehalten. |

### UC-001 Nutzerbeitritt

| Attribut | Wert |
|---|---|
| **ID** | UC-001 |
| **Name** | Nutzerbeitritt |
| **Akteur** | Nutzer |
| **Voraussetzungen** | App geöffnet. Kein Name in Session vorhanden. |
| **Hauptszenario** | 1. App zeigt Namenseingabefeld an. <br> 2. Nutzer gibt Namen ein (max. 30 Zeichen). <br> 3. Nutzer bestätigt den Namen. <br> 4. App prüft: Name nicht leer, nicht bereits aktiv vergeben (case-insensitive). <br> 5. App speichert den Namen in der Session. <br> 6. App navigiert zur Chat-Liste. |
| **Nachbedingungen** | Name ist in der Session gespeichert. Chat-Liste wird angezeigt. |
| **Alternative Szenarien** | 4a. Name ist leer: <br> 4a.1 App zeigt Validierungsfehler "Name darf nicht leer sein". <br> 4a.2 -> 2. <br><br> 4b. Name ist bereits vergeben (case-insensitive): <br> 4b.1 App zeigt Validierungsfehler "Name bereits vergeben, bitte einen anderen wählen". <br> 4b.2 -> 2. |
| **Ausnahmeszenarien** | 4c. Server nicht erreichbar bei Namensvalidierung: <br> 4c.1 App zeigt Fehlermeldung "Verbindung zum Server fehlgeschlagen". <br> 4c.2 ENDE (-) |

### Detailanforderungen

| ID | Detailanforderung |
|---|---|
| R001 | Ein Nutzer kann einen Namen mit maximal 30 Zeichen eingeben. |
| R002 | Das System speichert den bestätigten Namen in der Session. |
| R003 | Das System navigiert nach erfolgreichem Beitritt zur Chat-Liste. |
| R015 | Das System verhindert einen Beitritt mit leerem Namen. |
| R016 | Das System verhindert einen Beitritt mit einem Namen, der bereits einer aktiven Session zugeordnet ist (case-insensitive). |

---

## F2 — Chaterstellung

| | |
|---|---|
| **Zweck** | Nutzer kann einen neuen Chat mit einem Titel anlegen. |
| **Umsetzungsidee** | Eingabefeld für den Titel + Erstellen-Button. Titel wird serverseitig auf Eindeutigkeit geprüft. Chat wird im Backend gespeichert und erscheint nach Bestätigung in der Chat-Liste. |

### UC-002 Chaterstellung

| Attribut | Wert |
|---|---|
| **ID** | UC-002 |
| **Name** | Chaterstellung |
| **Akteur** | Nutzer |
| **Voraussetzungen** | UC-001 abgeschlossen. Chat-Liste ist sichtbar. |
| **Hauptszenario** | 1. Nutzer klickt auf "Chat erstellen". <br> 2. App zeigt Titeleingabefeld an. <br> 3. Nutzer gibt Titel ein (max. 50 Zeichen). <br> 4. Nutzer bestätigt. <br> 5. App sendet Anfrage ans Backend. <br> 6. Backend prüft: Titel nicht leer, nicht bereits vergeben (case-insensitive). <br> 7. Backend legt Chat an und gibt Chat-ID zurück. <br> 8. App fügt neuen Chat in die Chat-Liste ein. |
| **Nachbedingungen** | Chat ist im Backend gespeichert. Chat-Liste enthält den neuen Eintrag. |
| **Alternative Szenarien** | 6a. Titel ist leer: <br> 6a.1 App zeigt Validierungsfehler "Titel darf nicht leer sein". <br> 6a.2 -> 3. <br><br> 6b. Titel bereits vergeben (case-insensitive): <br> 6b.1 App zeigt Validierungsfehler "Chatname bereits vergeben". <br> 6b.2 -> 3. |
| **Ausnahmeszenarien** | 5a. Server nicht erreichbar: <br> 5a.1 App zeigt Fehlermeldung "Chat konnte nicht erstellt werden". <br> 5a.2 ENDE (-) |

### Detailanforderungen

| ID | Detailanforderung |
|---|---|
| R004 | Ein Nutzer kann einen neuen Chat mit einem Titel (max. 50 Zeichen) erstellen. |
| R005 | Das System fügt den neu erstellten Chat nach Serverbestätigung in die Chat-Liste ein. |
| R014 | Das System verhindert die Erstellung eines Chats mit leerem Titel. |
| R017 | Das System verhindert die Erstellung eines Chats mit einem bereits vergebenen Titel (case-insensitive). |

---

## F3 — Nachrichtenanzeige

| | |
|---|---|
| **Zweck** | Nutzer sieht die bisherigen Nachrichten eines Chats. |
| **Umsetzungsidee** | Nachrichten werden beim Öffnen des Chats geladen und danach alle 3 Sekunden via Polling aktualisiert. |

### UC-003 Nachrichtenanzeige

| Attribut | Wert |
|---|---|
| **ID** | UC-003 |
| **Name** | Nachrichtenanzeige |
| **Akteur** | Nutzer |
| **Voraussetzungen** | UC-001 abgeschlossen. Chat-Liste sichtbar. |
| **Hauptszenario** | 1. Nutzer wählt einen Chat aus der Liste. <br> 2. App lädt die letzten 100 Nachrichten des Chats vom Backend. <br> 3. App zeigt Nachrichten chronologisch an (älteste oben, neueste unten). <br> 4. Jede Nachricht zeigt Absendername und absoluten Zeitstempel (HH:MM). <br> 5. App scrollt automatisch zur neuesten Nachricht. <br> 6. App aktualisiert die Nachrichtenliste alle 3 Sekunden via Polling. |
| **Nachbedingungen** | Nachrichten des gewählten Chats sind angezeigt. Polling läuft aktiv. |
| **Alternative Szenarien** | 2a. Chat enthält keine Nachrichten: <br> 2a.1 App zeigt Text "Noch keine Nachrichten. Schreibe die erste Nachricht." |
| **Ausnahmeszenarien** | 2b. Server nicht erreichbar: <br> 2b.1 App zeigt Fehlermeldung "Nachrichten konnten nicht geladen werden". <br> 2b.2 ENDE (-) |

### Detailanforderungen

| ID | Detailanforderung |
|---|---|
| R006 | Ein Nutzer kann einen Chat aus der Liste öffnen. |
| R007 | Das System lädt und zeigt die letzten 100 Nachrichten eines Chats chronologisch an. |
| R008 | Jede Nachricht zeigt den Absendernamen und einen absoluten Zeitstempel im Format HH:MM. |
| R009 | Das System aktualisiert die Nachrichtenliste automatisch alle 3 Sekunden via Polling. |
| R018 | Das System scrollt beim Öffnen eines Chats und nach dem Senden einer Nachricht automatisch zur neuesten Nachricht. |

---

## F4 — Nachrichtenversand

| | |
|---|---|
| **Zweck** | Nutzer kann eine Textnachricht an alle Teilnehmer des Chats senden. |
| **Umsetzungsidee** | Eingabefeld mit Senden-Button. Nachricht wird ans Backend gesendet und nach Bestätigung im Chatverlauf angezeigt. Bei leerem Feld ist der Versand blockiert. |

### UC-004 Nachrichtenversand

| Attribut | Wert |
|---|---|
| **ID** | UC-004 |
| **Name** | Nachrichtenversand |
| **Akteur** | Nutzer |
| **Voraussetzungen** | UC-001 abgeschlossen. Chat ist geöffnet (UC-003 aktiv). |
| **Hauptszenario** | 1. Nutzer gibt Nachrichtentext ins Eingabefeld ein (max. 500 Zeichen). <br> 2. Nutzer sendet die Nachricht via Senden-Button oder Enter-Taste. <br> 3. App sendet Nachricht mit Absendername und serverseitigem Zeitstempel ans Backend. <br> 4. Backend speichert Nachricht und bestätigt. <br> 5. App hängt Nachricht an den Chatverlauf an und scrollt zur neuesten Nachricht. <br> 6. Eingabefeld wird geleert. |
| **Nachbedingungen** | Nachricht ist im Backend gespeichert. Chatverlauf zeigt die neue Nachricht. |
| **Alternative Szenarien** | 1a. Eingabefeld ist leer: <br> 1a.1 Senden-Button und Enter-Taste sind deaktiviert. |
| **Ausnahmeszenarien** | 3a. Server nicht erreichbar: <br> 3a.1 App zeigt Fehlermeldung "Nachricht konnte nicht gesendet werden". <br> 3a.2 Eingabefeld bleibt gefüllt. <br> 3a.3 ENDE (-) |

### Detailanforderungen

| ID | Detailanforderung |
|---|---|
| R010 | Ein Nutzer kann einen Nachrichtentext mit maximal 500 Zeichen eingeben. |
| R011 | Ein Nutzer kann eine Nachricht via Senden-Button oder Enter-Taste absenden. |
| R012 | Das System zeigt die gesendete Nachricht nach Serverbestätigung im Chatverlauf an. |
| R013 | Das System deaktiviert den Senden-Button und die Enter-Taste bei leerem Eingabefeld. |
| R019 | Das System behält den Nachrichtentext im Eingabefeld, wenn der Sendevorgang fehlschlägt. |

---

## F5 — Chat-Beitritt

| | |
|---|---|
| **Zweck** | Nutzer kann einem bestehenden Chat gezielt über dessen Namen beitreten, ohne ihn in der Liste suchen zu müssen. |
| **Umsetzungsidee** | Eingabefeld "Chat beitreten" in der Sidebar. Bei Bestätigung sucht das System den Chat case-insensitiv nach exaktem Namen und öffnet ihn direkt. |

### UC-005 Chat-Beitritt

| Attribut | Wert |
|---|---|
| **ID** | UC-005 |
| **Name** | Chat-Beitritt |
| **Akteur** | Nutzer |
| **Voraussetzungen** | UC-001 abgeschlossen. Chat-Liste ist sichtbar. |
| **Hauptszenario** | 1. Nutzer klickt auf "Chat beitreten". <br> 2. App zeigt Eingabefeld für den Chatnamen an. <br> 3. Nutzer gibt den Namen des Chats ein. <br> 4. Nutzer bestätigt. <br> 5. System sucht einen Chat mit exakt diesem Namen (case-insensitive). <br> 6. System öffnet den gefundenen Chat und markiert ihn in der Liste als aktiv. |
| **Nachbedingungen** | Chat ist geöffnet. Nachrichten werden angezeigt (UC-003 aktiv). |
| **Alternative Szenarien** | 4a. Eingabefeld ist leer: <br> 4a.1 Beitreten-Button ist deaktiviert. <br><br> 5a. Kein Chat mit diesem Namen gefunden: <br> 5a.1 System zeigt Fehlermeldung "Kein Chat mit diesem Namen gefunden." <br> 5a.2 Eingabefeld bleibt gefüllt. <br> 5a.3 -> 3. |
| **Ausnahmeszenarien** | — |

### Detailanforderungen

| ID | Detailanforderung |
|---|---|
| R020 | Ein Nutzer kann einen Chatnamen eingeben, um einem bestehenden Chat beizutreten. |
| R021 | Das System sucht den Chat case-insensitiv nach exaktem Namen und öffnet ihn bei Treffer. |
| R022 | Das System zeigt eine Fehlermeldung, wenn kein Chat mit dem eingegebenen Namen existiert. |
| R023 | Das System lässt den Beitreten-Button deaktiviert, solange das Eingabefeld leer ist. |
| R024 | Das System behält den eingegebenen Namen im Feld, wenn kein Chat gefunden wurde. |

---

## Nicht im MVP

| Feature | Grund |
|---|---|
| Login / Passwort | Overhead, kein Mehrwert für Kern-Chat |
| Mehrere Teilnehmer-Rollen | Erhöht Komplexität ohne MVP-Nutzen |
| Gelesen-Status | Nicht notwendig für Grundfunktion |
| Nachrichten löschen | Kein Kern-Feature |
| Rollen (Lehrer/Schüler) | Erhöht Komplexität ohne MVP-Nutzen |

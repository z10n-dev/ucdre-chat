```mermaid
classDiagram
    class Nutzer {
        +String id
        +String name
    }

    class Chat {
        +String id
        +String titel
    }

    class Nachricht {
        +String id
        +String inhalt
        +DateTime gesendetAt
        +senden() void
    }

    Nutzer "1..*" -- "1" Chat : nimmt teil
    Nutzer "1" --> "0..*" Nachricht : verfasst
    Chat "1" *-- "0..*" Nachricht : enthält
```

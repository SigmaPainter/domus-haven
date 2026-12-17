# HomeAI — Ontwikkelhandleiding

**Project:** Persoonlijke AI-assistent voor thuis
**Programmeertaal:** Python
**Cloudplatform:** Microsoft Azure
**Backend:** FastAPI
**Database:** SQLite → PostgreSQL
**AI:** OpenAI API / eventueel lokaal LLM
**Doel:** Een intelligente assistent die kennis heeft van een specifieke woning, voorwerpen kan terugvinden, apparaten kan uitleggen en vragen kan beantwoorden.

---

# 1. Projectomschrijving

HomeAI wordt een persoonlijke AI-assistent die informatie bevat over de woning en de voorwerpen en apparaten die daarin aanwezig zijn.

De gebruikers kunnen via tekst of spraak vragen stellen zoals:

- Waar ligt mijn afstandsbediening?
- Hoe gebruik ik de magnetron?
- Waar liggen mijn medicijnen?
- Hoe zet ik de televisie aan?
- Hoe werkt de wasmachine?
- Waar kan ik mijn bril vinden?

De AI gebruikt een eigen kennisdatabase met informatie over de woning om relevante antwoorden te genereren.

Het doel is niet om een volledig nieuw taalmodel te trainen, maar om een bestaand AI-model te combineren met een eigen kennisdatabase.

## 1.1 Functionaliteiten

| Functionaliteit | Beschrijving |
|---|---|
| Voorwerpen zoeken | Locaties van voorwerpen opvragen |
| Apparaten uitleggen | Gebruiksaanwijzingen opvragen |
| Kennisdatabase | Informatie over de woning opslaan |
| Objectherkenning | Voorwerpen herkennen aan de hand van foto's |
| Spraakherkenning | Vragen stellen via een microfoon |
| Spraakgeneratie | Antwoorden laten uitspreken |
| AI-assistent | Vragen begrijpen en beantwoorden |
| Webinterface | Applicatie bedienen via tablet of telefoon |

---

# 2. Technologieën en architectuur

## 2.1 Programmeertaal

**Python**

Python wordt de hoofdtaal van het project.

Redenen:
- Sterk ecosysteem voor AI en Machine Learning.
- Uitgebreide ondersteuning voor Computer Vision.
- Veel beschikbare AI-modellen en libraries.
- Goede integratie met Microsoft Azure.
- Geschikt voor backendontwikkeling.

C# en .NET zijn voor dit project niet noodzakelijk.

## 2.2 Backend

**FastAPI**

FastAPI wordt gebruikt om de backend en REST API te ontwikkelen.

Verantwoordelijkheden:
- HTTP-verzoeken verwerken.
- Databasegegevens opvragen.
- AI-modellen aanroepen.
- Gebruikersvragen verwerken.
- Gegevens beschikbaar stellen aan de frontend.

Documentatie: https://fastapi.tiangolo.com/

## 2.3 Database

**SQLite → PostgreSQL**

Begin met SQLite voor lokale ontwikkeling.

Later kun je overstappen naar PostgreSQL wanneer de applicatie naar Azure verhuist.

De database bevat:
- Kamers.
- Voorwerpen.
- Locaties.
- Apparaten.
- Gebruiksaanwijzingen.
- Afbeeldingen.
- Eventuele aanvullende woninginformatie.

## 2.4 AI-integratie

**OpenAI API of een lokaal taalmodel**

Het taalmodel is verantwoordelijk voor:
- Natuurlijke taal begrijpen.
- Gebruikersvragen interpreteren.
- Relevante informatie verwerken.
- Begrijpelijke antwoorden formuleren.

Een eigen taalmodel trainen is aanvankelijk niet nodig.

## 2.5 RAG en embeddings

**Retrieval-Augmented Generation (RAG)**

RAG zorgt ervoor dat het taalmodel informatie uit de eigen kennisdatabase kan gebruiken.

Werking:
1. Gebruiker stelt een vraag.
2. De applicatie zoekt relevante informatie.
3. De gevonden informatie wordt aan het taalmodel gegeven.
4. Het taalmodel formuleert een antwoord.

Embeddings kunnen worden gebruikt om informatie op basis van betekenis te vinden in plaats van alleen exacte woorden.

## 2.6 Computer Vision

**OpenCV en Vision AI**

OpenCV wordt gebruikt voor beeldverwerking.

Een vision-model kan foto's inhoudelijk analyseren en voorwerpen herkennen.

Mogelijke toepassingen:
- Afstandsbedieningen herkennen.
- Apparaten identificeren.
- Knoppen op apparaten herkennen.
- Foto's koppelen aan objecten in de database.

OpenCV is niet zelf een algemeen AI-herkenningsmodel.

## 2.7 Spraakherkenning

**Whisper en Piper**

Whisper:
- Spraak omzetten naar tekst.
- Gebruikersvragen verwerken.

Piper:
- Tekst omzetten naar gesproken antwoorden.
- Lokale spraakgeneratie.

## 2.8 Frontend

**HTML, CSS en JavaScript**

De frontend wordt een eenvoudige webinterface die geschikt is voor tablets en telefoons.

Belangrijke eigenschappen:
- Grote knoppen.
- Duidelijke teksten.
- Eenvoudige navigatie.
- Microfoonbediening.
- Visuele instructies.

## 2.9 Cloudplatform

**Microsoft Azure**

Azure wordt gebruikt voor het hosten en beheren van de applicatie.

Belangrijke diensten:

| Azure-dienst | Functie |
|---|---|
| Azure App Service | Python-backend hosten |
| Azure Database for PostgreSQL | Database hosten |
| Azure Blob Storage | Foto's en bestanden opslaan |
| Azure AI-diensten | AI-functionaliteiten |
| Azure Key Vault | Gevoelige configuratie en sleutels beheren |
| Microsoft Entra ID | Identiteit en toegangsbeheer |

Documentatie: https://learn.microsoft.com/en-us/azure/

---

# 3. Ontwikkelarchitectuur

De uiteindelijke architectuur ziet er ongeveer als volgt uit:

```text
                  FRONTEND
             HTML / CSS / JavaScript
                       |
                       |
                    REST API
                       |
                       |
                PYTHON + FASTAPI
                       |
          +------------+------------+
          |            |            |
          |            |            |
       DATABASE       AI          SERVICES
          |            |            |
       PostgreSQL    OpenAI       Computer Vision
                    / LLM         Speech Processing
                       |
                       |
                 MICROSOFT AZURE
                       |
          +------------+------------+
          |            |            |
       App Service   Database   Blob Storage
```

De applicatie wordt eerst volledig lokaal ontwikkeld. Azure wordt pas toegevoegd wanneer de basisapplicatie werkt.

---

# 4. Ontwikkelfases

## Fase 1 — Basisapplicatie

Doel: een werkende Python-backend ontwikkelen.

Taken:
- Python-project aanmaken.
- Virtuele omgeving beheren met uv.
- FastAPI installeren.
- Projectstructuur opzetten.
- Eerste API-endpoints ontwikkelen.
- API-documentatie bekijken.

Resultaat: een werkende lokale backend.

## Fase 2 — Kennisdatabase

Doel: informatie over de woning opslaan en opvragen.

Taken:
- SQLite implementeren.
- Databasemodellen ontwerpen.
- Kamers registreren.
- Voorwerpen registreren.
- Locaties opslaan.
- Gebruiksaanwijzingen toevoegen.
- Afbeeldingen koppelen.
- CRUD-functionaliteiten ontwikkelen.

CRUD staat voor Create, Read, Update en Delete.

Resultaat: een werkende kennisdatabase zonder AI.

## Fase 3 — AI-integratie

Doel: gebruikersvragen laten beantwoorden door een taalmodel.

Taken:
- OpenAI API integreren.
- Gebruikersvragen verwerken.
- Relevante databasegegevens ophalen.
- AI-antwoorden genereren.
- RAG implementeren.
- Embeddings onderzoeken.
- Antwoorden baseren op beschikbare informatie.

Resultaat: een AI-assistent die vragen over de woning kan beantwoorden.

## Fase 4 — Computer Vision

Doel: afbeeldingen gebruiken om voorwerpen te herkennen.

Taken:
- Foto's toevoegen aan de database.
- Afbeeldingen verwerken met OpenCV.
- Vision AI integreren.
- Voorwerpen herkennen.
- Afbeeldingen koppelen aan databasegegevens.

Resultaat: de AI kan informatie over voorwerpen ophalen aan de hand van foto's.

## Fase 5 — Spraakherkenning

Doel: de applicatie via spraak bedienen.

Taken:
- Whisper integreren.
- Spraak omzetten naar tekst.
- Tekst naar de backend sturen.
- Antwoorden genereren.
- Piper integreren.
- Antwoorden uitspreken.

Resultaat: een spraakgestuurde AI-assistent.

## Fase 6 — Gebruikersinterface

Doel: een gebruiksvriendelijke applicatie ontwikkelen.

Taken:
- Webinterface maken.
- Chatfunctionaliteit toevoegen.
- Microfoonbediening implementeren.
- Afbeeldingen tonen.
- Instructies visueel weergeven.
- Interface optimaliseren voor tablets en telefoons.

Resultaat: een complete gebruikersapplicatie.

## Fase 7 — Microsoft Azure

Doel: HomeAI online beschikbaar maken.

Taken:
- Azure-account en resourceomgeving inrichten.
- Azure App Service configureren.
- Python-backend deployen.
- PostgreSQL op Azure configureren.
- Blob Storage gebruiken voor afbeeldingen.
- Omgevingsvariabelen en secrets beveiligen.
- Authenticatie en toegangsbeheer implementeren.
- Logging en monitoring configureren.

Resultaat: een gehoste applicatie die via internet toegankelijk is.

---

# 5. Eerste ontwikkelomgeving opzetten

De lokale ontwikkelomgeving wordt opgezet met Python en uv.

## Stap 1 — Project aanmaken

```bash
cd ~/Projects

uv init HomeAI --bare

cd HomeAI
```

## Stap 2 — FastAPI installeren

```bash
uv add "fastapi[standard]"
```

## Stap 3 — Projectstructuur

```text
HomeAI/
│
├── database/
│
├── images/
│
├── src/
│   └── homeai/
│       ├── __init__.py
│       ├── main.py
│       │
│       ├── api/
│       │   └── __init__.py
│       │
│       ├── database/
│       │   └── __init__.py
│       │
│       ├── models/
│       │   └── __init__.py
│       │
│       └── services/
│           └── __init__.py
│
├── pyproject.toml
├── uv.lock
└── README.md
```

## Stap 4 — Eerste applicatie

Bestand: `src/homeai/main.py`

```python
from fastapi import FastAPI

app = FastAPI(
    title="HomeAI",
    description="Personal Home Assistant",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to HomeAI"
    }
```

## Stap 5 — Applicatie starten

```bash
uv run fastapi dev src/homeai/main.py
```

Open:

- http://127.0.0.1:8000
- http://127.0.0.1:8000/docs

De tweede URL toont de interactieve API-documentatie.

---

# 6. Databaseontwerp

De eerste versie gebruikt vier tabellen.

## Rooms

Bevat informatie over de ruimtes in huis.

| Kolom | Type |
|---|---|
| id | INTEGER |
| name | TEXT |
| description | TEXT |

## Objects

Bevat informatie over voorwerpen en apparaten.

| Kolom | Type |
|---|---|
| id | INTEGER |
| room_id | INTEGER |
| name | TEXT |
| location | TEXT |
| description | TEXT |

## Instructions

Bevat gebruiksaanwijzingen.

| Kolom | Type |
|---|---|
| id | INTEGER |
| object_id | INTEGER |
| title | TEXT |
| content | TEXT |

## Images

Bevat verwijzingen naar afbeeldingen.

| Kolom | Type |
|---|---|
| id | INTEGER |
| object_id | INTEGER |
| file_path | TEXT |
| description | TEXT |

Relaties:
- Eén kamer kan meerdere voorwerpen bevatten.
- Eén voorwerp kan meerdere instructies bevatten.
- Eén voorwerp kan meerdere afbeeldingen bevatten.

---

# 7. AI en RAG

De AI krijgt niet automatisch toegang tot alle informatie in de database.

De backend moet eerst relevante informatie ophalen.

Voorbeeld:

Gebruikersvraag:

"Hoe gebruik ik de magnetron?"

Verwerking:

1. De backend ontvangt de vraag.
2. De applicatie zoekt naar de magnetron.
3. De gebruiksaanwijzing wordt opgehaald.
4. De informatie wordt naar het taalmodel gestuurd.
5. Het taalmodel genereert een antwoord.
6. De frontend toont het antwoord.

Belangrijk: de AI moet aangeven wanneer informatie ontbreekt. Het systeem mag geen locaties, eigenschappen of bedieningsinstructies verzinnen.

---

# 8. Azure-architectuur

Wanneer de applicatie lokaal werkt, kan deze naar Azure worden verplaatst.

Voorgestelde infrastructuur:

| Onderdeel | Azure-dienst |
|---|---|
| Backend | Azure App Service |
| Database | Azure Database for PostgreSQL |
| Afbeeldingen | Azure Blob Storage |
| Secrets | Azure Key Vault |
| Identiteit | Microsoft Entra ID |
| Monitoring | Azure Monitor |

De frontend kan aanvankelijk onderdeel zijn van dezelfde webapplicatie.

## Privacy en beveiliging

De woning bevat persoonlijke informatie. Daarom:

- Gebruik authenticatie.
- Beperk toegang tot de database.
- Bewaar API-sleutels niet in broncode.
- Gebruik HTTPS.
- Maak regelmatig back-ups.
- Beperk opslag van gevoelige gegevens.
- Zorg dat essentiële functies lokaal blijven werken wanneer internet uitvalt.

---

# 9. Leerroute

De volgende onderwerpen zijn belangrijk voor de ontwikkeling.

| Onderwerp | Prioriteit |
|---|---|
| Python | Hoog |
| Object-oriented programming | Hoog |
| SQL en SQLite | Hoog |
| REST API's | Hoog |
| FastAPI | Hoog |
| JSON | Hoog |
| API-integraties | Hoog |
| PostgreSQL | Hoog |
| RAG | Gemiddeld |
| Embeddings | Gemiddeld |
| Microsoft Azure | Gemiddeld |
| Computer Vision | Later |
| Machine Learning | Later |
| Spraakherkenning | Later |

C# en .NET zijn geen vereisten voor deze ontwikkelroute.

---

# 10. Concrete takenlijst

Werk de volgende taken in volgorde af.

### Fase 1: Basis
- [ ] Project HomeAI aanmaken.
- [ ] FastAPI installeren.
- [ ] Projectstructuur maken.
- [ ] Eerste API bouwen.
- [ ] API-documentatie bekijken.

### Fase 2: Database
- [ ] SQLite installeren/gebruiken.
- [ ] Databaseverbinding maken.
- [ ] Rooms-model maken.
- [ ] Objects-model maken.
- [ ] Instructions-model maken.
- [ ] Images-model maken.
- [ ] CRUD-functionaliteiten bouwen.
- [ ] Eerste vijf voorwerpen registreren.
- [ ] Zoekfunctionaliteit implementeren.

### Fase 3: AI
- [ ] OpenAI API integreren.
- [ ] Gebruikersvragen verwerken.
- [ ] Databasegegevens ophalen.
- [ ] AI-antwoorden genereren.
- [ ] RAG implementeren.
- [ ] Embeddings onderzoeken.

### Fase 4: Visueel en spraak
- [ ] Foto's koppelen aan voorwerpen.
- [ ] Vision AI integreren.
- [ ] Whisper integreren.
- [ ] Piper integreren.

### Fase 5: Frontend
- [ ] Webinterface maken.
- [ ] Chatfunctionaliteit bouwen.
- [ ] Spraakbediening toevoegen.
- [ ] Tabletinterface optimaliseren.

### Fase 6: Azure
- [ ] Azure-omgeving inrichten.
- [ ] App Service configureren.
- [ ] Backend deployen.
- [ ] PostgreSQL configureren.
- [ ] Blob Storage configureren.
- [ ] Beveiliging implementeren.
- [ ] Monitoring configureren.

---

# 11. Officiële documentatie

**Python en backend**
- Python: https://docs.python.org/3/
- FastAPI: https://fastapi.tiangolo.com/tutorial/
- SQLite: https://docs.python.org/3/library/sqlite3.html
- PostgreSQL: https://www.postgresql.org/docs/

**AI**
- OpenAI API: https://developers.openai.com/api/docs/
- Ollama: https://docs.ollama.com/
- OpenCV: https://docs.opencv.org/

**Microsoft Azure**
- Azure-documentatie: https://learn.microsoft.com/en-us/azure/
- Python App Service: https://learn.microsoft.com/en-us/azure/app-service/quickstart-python
- Azure Functions: https://learn.microsoft.com/en-us/azure/azure-functions/
- Azure Training: https://learn.microsoft.com/en-us/training/azure/

---

# 12. Einddoel

Een volledig werkende persoonlijke AI-assistent die:

1. Kennis heeft van de woning.
2. Voorwerpen en apparaten kan identificeren.
3. Locaties van voorwerpen kan opzoeken.
4. Gebruiksaanwijzingen kan uitleggen.
5. Vragen via tekst en spraak kan beantwoorden.
6. Afbeeldingen kan analyseren.
7. Begrijpelijke antwoorden kan uitspreken.
8. Via Microsoft Azure beschikbaar kan worden gemaakt.

**Ontwikkelstrategie:** eerst lokaal een betrouwbare kennisdatabase en backend bouwen, daarna AI-integratie toevoegen en uiteindelijk de applicatie naar Microsoft Azure verplaatsen.

Het project gebruikt Python als hoofdtaal. Azure levert de cloudinfrastructuur. C# en .NET zijn optioneel en vallen buiten de huidige scope.

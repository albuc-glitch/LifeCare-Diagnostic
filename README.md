# LifeCare Diagnostic

## Descrizione del progetto

LifeCare Diagnostic è un'applicazione web full-stack progettata per un'organizzazione del settore sanitario.

Il sistema consente la gestione delle anagrafiche dei pazienti e dei relativi referti medici attraverso un'architettura basata su API REST.

## Tecnologie utilizzate

- HTML5
- Tailwind CSS
- JavaScript
- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn

## Struttura del progetto

- `frontend/`: contiene l'interfaccia utente HTML e JavaScript.
- `backend/`: contiene il server FastAPI, i modelli del database e gli schemi Pydantic.

## Funzionalità principali

- Registrazione dei pazienti.
- Consultazione delle anagrafiche.
- Modifica dei dati anagrafici tramite API PUT.
- Inserimento dei referti medici.
- Consultazione dello storico clinico associato ai pazienti.

## Avvio del backend

Dalla cartella `backend`, installare le dipendenze:

```bash
pip install -r requirements.txt
```

Avviare il server:

```bash
uvicorn main:app --reload
```

Il backend sarà disponibile all'indirizzo:

`http://localhost:8000`

La documentazione interattiva delle API è disponibile all'indirizzo:

`http://localhost:8000/docs`

## Avvio del frontend

Dalla cartella `frontend`, avviare un server locale:

```bash
python -m http.server 5500
```

Aprire il browser all'indirizzo:

`http://localhost:5500`

## Database

Il progetto utilizza SQLite. Il database viene creato automaticamente dal backend attraverso i modelli SQLAlchemy al primo avvio, se il file non esiste.

Il repository contiene il codice sorgente e non il database dimostrativo locale.
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models
import schemas
from database import engine, SessionLocal
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# Crea fisicamente le tabelle se non esistono
models.Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # L'asterisco significa "Accetta connessioni da qualsiasi frontend"
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------
# FUNZIONE DI AIUTO: Apre e chiude il "taccuino" del database
# ---------------------------------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close() # Chiude la connessione quando abbiamo finito

# ---------------------------------------------------------
# LE NOSTRE API (ROTTE)
# ---------------------------------------------------------

@app.get("/")
def leggi_radice():
    return {"messaggio": "Benvenuto nel Cassetto Digitale di LifeCare Diagnostics!"}

# NUOVA ROTTA: Aggiungere un paziente
@app.post("/pazienti/")
def crea_paziente(paziente: schemas.PazienteCreate, db: Session = Depends(get_db)):
    
    # 1. Creiamo un oggetto "Paziente" usando il modello del database
    nuovo_paziente = models.Paziente(
        codice_fiscale=paziente.codice_fiscale,
        nome=paziente.nome,
        cognome=paziente.cognome,
        email=paziente.email
    )
    
    # 2. Lo aggiungiamo al taccuino della sessione
    db.add(nuovo_paziente)
    
    # 3. Salviamo definitivamente nel file clinica.db (Commit!)
    db.commit()
    
    # 4. Aggiorniamo l'oggetto per fargli avere l'ID generato automaticamente
    db.refresh(nuovo_paziente)
    
    # 5. Restituiamo i dati del paziente appena creato come conferma
    return nuovo_paziente

# NUOVA ROTTA: Aggiungere un referto medico per un paziente
@app.post("/referti/")
def crea_referto(referto: schemas.RefertoCreate, db: Session = Depends(get_db)):
    
    # 1. Creiamo l'oggetto "Referto" usando il modello del database
    nuovo_referto = models.Referto(
        paziente_id=referto.paziente_id,
        data_emissione=referto.data_emissione,
        tipologia=referto.tipologia,
        medico_refertante=referto.medico_refertante,
        esito=referto.esito
    )
    
    # 2. Lo aggiungiamo alla sessione temporanea
    db.add(nuovo_referto)
    
    # 3. Salviamo definitivamente nel file clinica.db
    db.commit()
    
    # 4. Aggiorniamo l'oggetto per ottenere l'ID del referto generato in automatico
    db.refresh(nuovo_referto)
    
    # 5. Restituiamo il referto creato
    return nuovo_referto

# NUOVA ROTTA GET: Leggere tutti i pazienti presenti nel database
@app.get("/pazienti/")
def leggi_pazienti(db: Session = Depends(get_db)):
    # Chiediamo al database di fare una query sulla tabella Paziente e darci tutti i risultati (.all())
    pazienti = db.query(models.Paziente).all()
    return pazienti

# NUOVA ROTTA GET: Leggere tutti i referti di un singolo paziente tramite il suo ID
@app.get("/pazienti/{paziente_id}/referti/")
def leggi_referti_paziente(paziente_id: int, db: Session = Depends(get_db)):
    # Cerchiamo nella tabella referti solo quelli che hanno il 'paziente_id' uguale a quello richiesto
    referti = db.query(models.Referto).filter(models.Referto.paziente_id == paziente_id).all()
    return referti

#NUOVA ROTTA PUT: Modificare i dati di un paziente esistente
@app.put("/pazienti/{paziente_id}")
def aggiorna_paziente(paziente_id: int, dati_nuovi: schemas.PazienteCreate, db: Session = Depends(get_db)):
    # 1. Cerchiamo il paziente nel database
     paziente_esistente = db.query(models.Paziente).filter(models.Paziente.id == paziente_id).first()

     # 2. Se il paziente non esiste, riamdniamo un messaggio di errore
     if not paziente_esistente:
        return {"errore": "Paziente non trovato"}
     # 3. Se esiste, aggiorniamo i suoi campi con i dati nuovi arrivati dal "buttafuori"
     paziente_esistente.codice_fiscale = dati_nuovi.codice_fiscale
     paziente_esistente.nome = dati_nuovi.nome
     paziente_esistente.cognome = dati_nuovi.cognome
     paziente_esistente.email = dati_nuovi.email

     # 4. Salviamo le modifiche nel databsase
     db.commit()
     db.refresh(paziente_esistente)

     # 5. Restituiamo il paziente aggiornato come conferma
     return paziente_esistente

# NUOVA ROTTA DELETE: Cancellare un paziente tramite il suo ID
@app.delete("/pazienti/{paziente_id}")
def cancella_paziente(paziente_id: int, db: Session = Depends(get_db)):
    # 1. Cerchiamo il paziente nel database
    paziente = db.query(models.Paziente).filter(models.Paziente.id == paziente_id).first()
    
    # 2. Se non esiste, errore
    if not paziente:
        return {"errore": "Paziente non trovato"}
    
    # 3. Se esiste, diciamo al database di eliminarlo dal taccuino
    db.delete(paziente)
    
    # 4. Confermiamo l'eliminazione sul file clinica.db
    db.commit()
    
    # 5. Restituiamo un messaggio di successo
    return {"messaggio": f"Paziente con ID {paziente_id} eliminato con successo!"}
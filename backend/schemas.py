from pydantic import BaseModel

# Questo è il modulo che l'utente deve compilare per registrarsi
class PazienteCreate(BaseModel):
    codice_fiscale: str
    nome: str
    cognome: str
    email: str

    # Configurazione extra: diciamo al buttafuori che questo schema
    # dovrà dialogare con il database (SQLAlchemy)
    class Config:
        from_attributes = True

        from pydantic import BaseModel

# Schema per il Paziente
class PazienteCreate(BaseModel):
    codice_fiscale: str
    nome: str
    cognome: str
    email: str

    class Config:
        from_attributes = True

# --- NUOVO: Schema per il Referto ---
class RefertoCreate(BaseModel):
    paziente_id: int          # L'ID del paziente a cui appartiene l'esame
    data_emissione: str       # Es. "19/05/2026"
    tipologia: str            # Es. "Esame del Sangue", "Radiografia"
    medico_refertante: str     # Es. "Dott. Claudio Rossi"
    esito: str                # Il testo del referto

    class Config:
        from_attributes = True
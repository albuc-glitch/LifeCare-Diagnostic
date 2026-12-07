from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from database import Base

# 1. Modello Paziente (diventerà la tabella 'pazienti')
class Paziente(Base):
    __tablename__ = "pazienti"

    id = Column(Integer, primary_key=True, index=True)
    codice_fiscale = Column(String, unique=True, index=True)
    nome = Column(String)
    cognome = Column(String)
    email = Column(String)

    # Questo crea il legame "1 a Molti" verso i referti
    referti = relationship("Referto", back_populates="proprietario")

# 2. Modello Referto (diventerà la tabella 'referti')
class Referto(Base):
    __tablename__ = "referti"

    id = Column(Integer, primary_key=True, index=True)
    paziente_id = Column(Integer, ForeignKey("pazienti.id")) # Chiave esterna
    data_emissione = Column(String) 
    tipologia = Column(String)
    medico_refertante = Column(String)
    esito = Column(Text)

    # Questo crea il legame a ritroso verso il paziente
    proprietario = relationship("Paziente", back_populates="referti")
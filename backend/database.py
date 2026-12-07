from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Diciamo a Python di creare un file chiamato "clinica.db" nella nostra cartella
DATABASE_URL = "sqlite:///./clinica.db"

# Creiamo il motore del database
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Creiamo una fabbrica di sessioni (serve per aprire e chiudere le connessioni quando leggiamo/scriviamo dati)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Questa sarà la classe base da cui partiranno i nostri modelli del database
Base = declarative_base()
from sqlalchemy import create_engine, Column, Integer, String, Text, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.settings import settings

# Create SQLAlchemy engine
engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()


# ==============================================================
#  Document Table
# ==============================================================
class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255))
    content = Column(Text)
    embedding = Column(Text)  # stored as JSON string
    similarity = Column(Float, default=0.0)


# ==============================================================
#  Initialize Database
# ==============================================================
def init_db():
    Base.metadata.create_all(bind=engine)

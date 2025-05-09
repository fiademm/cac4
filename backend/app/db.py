from sqlalchemy import create_engine, Column, Integer, Text, Boolean, TIMESTAMP, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config import DATABASE_URI

engine = create_engine(DATABASE_URI, echo=False)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class AccessLog(Base):
    __tablename__ = "access_log"
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(TIMESTAMP(timezone=True), server_default=func.now(), nullable=False)
    user_id = Column(Text)
    action = Column(Text)
    resource = Column(Text)
    trust_score = Column(Integer)
    decision = Column(Boolean)

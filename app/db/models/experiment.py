from sqlalchemy import Column, Integer, String, JSON
from app.db.database import Base


class ExperimentDB(Base):
    __tablename__ = "experiments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    variants = Column(JSON, nullable=False)

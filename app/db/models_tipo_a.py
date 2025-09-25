
from sqlalchemy import Column, Integer, String, DateTime, Text, Index
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()

class Plato(Base):
    __tablename__ = "platos"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(255), nullable=False, index=True)
    codigo = Column(String(50), unique=True, index=True)
    categoria = Column(String(100), index=True)
    precio = Column(Integer)
    descripcion = Column(Text)
    fecha_creacion = Column(DateTime, default=func.now(), index=True)

    __table_args__ = (
        Index('idx_categoria_precio', 'categoria', 'precio'),
    )

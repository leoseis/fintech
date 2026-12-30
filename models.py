from sqlalchemy import Column, Integer, String, Float
from database import Base
from sqlalchemy import Boolean

class Account(Base):
       __tablename__ = "accounts"

       id = Column(Integer, primary_key=True, index=True)
       account_name = Column(String(80), nullable=False)
       account_number = Column(String(10), unique=True, nullable=False)
       balance = Column(Float, default=0)
       currency = Column(String(3), default="NGN")



class Consent(Base):
     __tablename__ = "consents"


     id = Column(Integer, primary_key=True, index=True)
     account_id = Column(Integer, nullable=False)
     client_name = Column(String(100), nullable=False)
     scope = Column(String(100), nullable=False)
     status = Column(String(20), default="pending")


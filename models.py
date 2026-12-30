from sqlalchemy import Column, Integer, String, Float
from database import Base

class Account(Base):
       __tablename__ = "accounts"

       id = Column(Integer, primary_key=True, index=True)
       account_name = Column(String(80), nullable=False)
       account_number = Column(String(10), unique=True, nullable=False)
       balance = Column(Float, default=0)
       currency = Column(String(3), default="NGN")
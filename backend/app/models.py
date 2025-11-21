from sqlalchemy import Column, String, Text, Boolean
from .database import Base

class Record(Base):
    __tablename__ = "records"

    id = Column(String, primary_key=True, index=True)
    Type = Column(String)
    Source = Column(String)
    Date = Column(String)
    Client_Name = Column(String)
    Email = Column(String)
    Phone = Column(String)
    Company = Column(String)
    Service_Interest = Column(String)
    Amount = Column(String)
    VAT = Column(String)
    Total_Amount = Column(String)
    Invoice_Number = Column(String)
    Priority = Column(String)
    Message = Column(Text)
    status = Column(Text)
    approved = Column(Boolean, default=False)
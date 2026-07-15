from sqlalchemy import Column, Integer, String, Date, ForeignKey, Table
from sqlalchemy.orm import DeclarativeBase, relationship

class Base(DeclarativeBase):
    pass

patient_medication = Table(
    "patient_medication",
    Base.metadata,
    Column("patient_id", Integer, ForeignKey("patients.id"), primary_key=True),
    Column("medication_id", Integer, ForeignKey("medications.id"), primary_key=True)
)

class Doctor(Base):
    __tablename__ = "doctors"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    specialty = Column(String(255), nullable=False)
    patients = relationship("Patient", back_populates="doctor")

class Patient(Base):
    __tablename__ = "patients"
    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_code = Column(String(255), nullable=False, unique=True)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)
    doctor = relationship("Doctor", back_populates="patients")
    insurance = relationship("Insurance", back_populates="patient", uselist=False)
    medications = relationship("Medication", back_populates="patients", secondary=patient_medication)

class Insurance(Base):
    __tablename__ = "insurances"
    id = Column(Integer, primary_key=True, autoincrement=True)
    insurance_number = Column(String(255), nullable=False, unique=True)
    expiry_date = Column(Date, nullable=False)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False, unique=True)
    patient = relationship("Patient", back_populates="insurance")

class Medication(Base):
    __tablename__ = "medications"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    patients = relationship("Patient", back_populates="medications", secondary=patient_medication)
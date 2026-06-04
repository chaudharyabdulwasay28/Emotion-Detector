from sqlalchemy import create_engine, Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from datetime import datetime

# =========================
# DATABASE CONNECTION
# =========================
DATABASE_URL = "sqlite:///emotion_detector.db"

engine = create_engine(DATABASE_URL, echo=True)

Base = declarative_base()

SessionLocal = sessionmaker(bind=engine)


# =========================
# USER TABLE
# =========================
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    journals = relationship("Journal", back_populates="user")


# =========================
# JOURNAL TABLE
# =========================
class Journal(Base):
    __tablename__ = "journals"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    emotion = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="journals")
    suggestions = relationship("Suggestion", back_populates="journal")


# =========================
# SUGGESTION TABLE
# =========================
class Suggestion(Base):
    __tablename__ = "suggestions"

    id = Column(Integer, primary_key=True, index=True)
    journal_id = Column(Integer, ForeignKey("journals.id"))
    emotion_type = Column(String, nullable=False)
    suggestion_text = Column(Text, nullable=False)

    journal = relationship("Journal", back_populates="suggestions")


# =========================
# EMOTION LOG TABLE (NEW ADDED)
# =========================
class EmotionLog(Base):
    __tablename__ = "emotion_logs"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(Text, nullable=False)
    emotion = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


# =========================
# CREATE TABLES
# =========================
if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    print("Database and tables created successfully!")
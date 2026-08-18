from sqlalchemy import Column, Float, Integer, String

from app.database import Base


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)

    title = Column(String, nullable=False)

    short_intro = Column(String, nullable=False)

    category = Column(String, nullable=False)

    sub_category = Column(String, nullable=False)

    skills = Column(String, nullable=False)

    instructors = Column(String, nullable=False)

    rating = Column(Float, nullable=False)

    number_of_viewers = Column(Integer, nullable=False)
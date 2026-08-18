from typing import List, Optional

from pydantic import BaseModel


class RecommendationRequest(BaseModel):
    skills: List[str]

    category: Optional[str] = None

    sub_category: Optional[str] = None

    limit: int = 5


class CourseResponse(BaseModel):
    id: int

    title: str

    short_intro: str

    category: str

    sub_category: str

    skills: str

    instructors: str

    rating: float

    number_of_viewers: int

    similarity_score: float
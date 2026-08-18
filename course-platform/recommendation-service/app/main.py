from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from app.crud import get_courses_dataframe
from app.database import Base, engine, get_db
from app.models import Course
from app.recommendation import RecommendationEngine
from app.schemas import RecommendationRequest


app = FastAPI(
    title="Recommendation Service",
    version="1.0.0",
)


# Create database tables if they do not already exist
Base.metadata.create_all(bind=engine)


engine = RecommendationEngine()


@app.get("/")
def root():
    return {
        "service": "Recommendation Service",
        "status": "Running",
    }

@app.post("/api/v1/recommendations")
def recommend(
    request: RecommendationRequest,
    db: Session = Depends(get_db),
):
    # Fetch courses from PostgreSQL
    df = get_courses_dataframe(
        db=db,
        category=request.category,
        sub_category=request.sub_category,
    )

    # Generate recommendations
    recommendations = engine.recommend_courses(
        df=df,
        skills=request.skills,
        category=request.category,
        sub_category=request.sub_category,
        limit=request.limit,
    )

    return recommendations
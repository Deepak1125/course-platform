from fastapi import Depends, FastAPI, Query
from sqlalchemy.orm import Session

from app.crud import (
    get_courses_dataframe,
    get_all_categories,
    get_subcategories_by_category,
    get_skills_by_category_subcategory,
)
from app.database import get_db
from app.recommendation import RecommendationEngine
from app.schemas import RecommendationRequest

app = FastAPI(
    title="Recommendation Service",
    version="1.0.0",
)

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


@app.get("/api/v1/recommendations/filters/categories")
def get_categories(db: Session = Depends(get_db)):
    """
    Get all available categories for filtering.
    """
    categories = get_all_categories(db)
    return {
        "categories": categories,
        "total": len(categories),
    }


@app.get("/api/v1/recommendations/filters/subcategories")
def get_subcategories(
    category: str = Query(..., description="Category to filter subcategories"),
    db: Session = Depends(get_db),
):
    """
    Get all available sub-categories for a given category.
    """
    subcategories = get_subcategories_by_category(db, category)
    return {
        "category": category,
        "subcategories": subcategories,
        "total": len(subcategories),
    }


@app.get("/api/v1/recommendations/filters/skills")
def get_skills(
    category: str = Query(..., description="Category to filter skills"),
    subcategory: str = Query(..., description="Sub-category to filter skills"),
    db: Session = Depends(get_db),
):
    """
    Get all available skills for a given category and sub-category.
    """
    skills = get_skills_by_category_subcategory(db, category, subcategory)
    return {
        "category": category,
        "subcategory": subcategory,
        "skills": skills,
        "total": len(skills),
    }
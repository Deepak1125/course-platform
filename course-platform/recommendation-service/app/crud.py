import pandas as pd
from sqlalchemy.orm import Session
from app.recommendation import normalize_skill
from app.models import Course

def get_all_courses(db: Session):
    """
    Fetch all courses.
    """
    return db.query(Course).all()


def get_filtered_courses(
    db: Session,
    category: str | None = None,
    sub_category: str | None = None,
):

    query = db.query(Course)

    if category:
        query = query.filter(Course.category == category)

    if sub_category:
        query = query.filter(Course.sub_category == sub_category)

    return query.all()


def get_course_by_id(
    db: Session,
    course_id: int,
):
    """
    Fetch a single course.
    """

    return (
        db.query(Course)
        .filter(Course.id == course_id)
        .first()
    )


def get_courses_dataframe(
    db: Session,
    category: str | None = None,
    sub_category: str | None = None,
) -> pd.DataFrame:
    """
    Fetch courses and return a cleaned Pandas DataFrame.
    """

    courses = get_filtered_courses(
        db,
        category,
        sub_category,
    )

    data = [
        {
            "Title": course.title,
            "Short Intro": course.short_intro,
            "Category": course.category,
            "Sub-Category": course.sub_category,
            "Skills": [
                normalize_skill(skill)
                for skill in str(course.skills).split(",")
                if skill.strip()
            ],
            "Instructors": course.instructors,
            "Rating": course.rating,
            "Number of viewers": course.number_of_viewers,
        }
        for course in courses
    ]

    df = pd.DataFrame(data)

    if df.empty:
        return df

    # Convert rating to numeric
    df["Rating"] = pd.to_numeric(
        df["Rating"],
        errors="coerce",
    )

    # Convert viewers to numeric
    df["Number of viewers"] = (
        df["Number of viewers"]
        .astype(str)
        .str.replace(",", "", regex=False)
    )

    df["Number of viewers"] = pd.to_numeric(
        df["Number of viewers"],
        errors="coerce",
    )

    # Remove invalid rows
    df = df.dropna(
        subset=[
            "Rating",
            "Number of viewers",
        ]
    )

    return df.reset_index(drop=True)


def get_all_categories(db: Session) -> list[str]:
    """
    Fetch all unique categories.
    """
    categories = db.query(Course.category).distinct().all()
    return sorted([cat[0] for cat in categories if cat[0]])


def get_subcategories_by_category(
    db: Session,
    category: str,
) -> list[str]:
    """
    Fetch all unique sub-categories for a given category.
    """
    subcategories = (
        db.query(Course.sub_category)
        .filter(Course.category == category)
        .distinct()
        .all()
    )
    return sorted([subcat[0] for subcat in subcategories if subcat[0]])


def get_skills_by_category_subcategory(
    db: Session,
    category: str,
    sub_category: str,
) -> list[str]:
    """
    Fetch all unique skills for a given category and sub-category.
    """
    courses = (
        db.query(Course.skills)
        .filter(Course.category == category)
        .filter(Course.sub_category == sub_category)
        .all()
    )
    
    skills_set = set()
    for course_skills in courses:
        if course_skills[0]:
            skills = [
                normalize_skill(skill)
                for skill in str(course_skills[0]).split(",")
                if skill.strip()
            ]
            skills_set.update(skills)
    
    return sorted(list(skills_set))
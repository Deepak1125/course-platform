from app.recommendation import RecommendationEngine

engine = RecommendationEngine()

courses = engine.recommend_courses(
    skills=[
        "Python",
        "Machine Learning",
        "Pandas",
    ],
    category="Computer Science",
    sub_category="Data Analysis",
    limit=5,
)

print("\n" + "=" * 80)
print("TOP RECOMMENDATIONS")
print("=" * 80)

if not courses:
    print("No recommendations found.")

for i, course in enumerate(courses, start=1):

    print(f"\n{i}. {course['Title']}")
    print("-" * 80)
    print(f"Category        : {course['Category']}")
    print(f"Sub-Category    : {course['Sub-Category']}")
    print(f"Rating          : {course['Rating']}")
    print(f"Viewers         : {course['Number of viewers']}")
    print(f"Similarity      : {course['similarity_score']:.4f}")
    print(f"Quality Score   : {course['quality_score']:.4f}")
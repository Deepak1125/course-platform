import requests


url = "http://127.0.0.1:8000/api/v1/recommendations"


test_cases = [
    {
        "name": "Frontend - Computer Science",
        "skills": [
            "HTML and CSS",
            "JavaScript",
            "React (Web Framework)",
        ],
        "category": "Computer Science",
    },
    {
        "name": "Frontend - Software Development",
        "skills": [
            "HTML and CSS",
            "JavaScript",
            "React (Web Framework)",
        ],
        "category": "Computer Science",
        "sub_category": "Software Development",
    },
    {
        "name": "Data Science - Machine Learning",
        "skills": [
            "Python Programming",
            "Machine Learning",
            "Data Science",
        ],
        "category": "Data Science",
        "sub_category": "Machine Learning",
    },
    {
        "name": "Cloud Engineer - Computer Science",
        "skills": [
            "Cloud Computing",
            "AWS cloud",
            "DevOps",
        ],
        "category": "Computer Science",
    },
    {
        "name": "Invalid Sub-Category Fallback",
        "skills": [
            "Python Programming",
            "Machine Learning",
        ],
        "category": "Computer Science",
        "sub_category": "Non Existing Sub Category",
    },
]


for test in test_cases:

    print("=" * 100)
    print(f"TEST CASE : {test['name']}")
    print(f"Skills    : {test['skills']}")
    print(f"Category  : {test.get('category')}")
    print(f"Sub-Category : {test.get('sub_category')}")
    print("=" * 100)

    payload = {
        "skills": test["skills"],
        "limit": 5,
    }

    if "category" in test:
        payload["category"] = test["category"]

    if "sub_category" in test:
        payload["sub_category"] = test["sub_category"]

    response = requests.post(
        url,
        json=payload,
    )

    print(f"Status Code : {response.status_code}")
    print()

    if response.status_code == 200:

        recommendations = response.json()

        if not recommendations:
            print("No recommendations found.")

        for index, course in enumerate(
            recommendations,
            start=1,
        ):
            print(
                f"{index}. {course['Title']}"
            )

            print(
                f"Category       : "
                f"{course['Category']}"
            )

            print(
                f"Sub-Category   : "
                f"{course['Sub-Category']}"
            )

            print(
                f"Matched Skills : "
                f"{course['match_count']}"
            )

            print(
                f"Course Skills  : "
                f"{course['Skills']}"
            )

            print(
                f"Rating         : "
                f"{course['Rating']}"
            )

            print(
                f"Viewers        : "
                f"{course['Number of viewers']}"
            )

            print(
                f"Quality Score  : "
                f"{course['quality_score']:.4f}"
            )

            print("-" * 80)

    else:
        print(response.text)

    print()
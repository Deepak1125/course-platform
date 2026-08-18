# Recommendation Service — Integration Guide

## 1. Repository

GitHub Repository:

`git clone https://github.com/Deepak1125/recommendation-service.git`

The Recommendation Service is a Python FastAPI microservice responsible for recommending courses based on the skills selected by the user.

---

## 2. Responsibility

The service provides:

* Skill-based course recommendations
* Category filtering
* Sub-category filtering
* Exact skill matching
* Match-count based ranking
* Rating and viewer count as quality tie-breakers
* Courses with `0` skill matches are excluded

---

## 3. Current Architecture

```text
User
  |
  v
Frontend
  |
  v
API Gateway
  |
  v
Recommendation Service
  |
  +---- PostgreSQL
  |
  +---- Course Dataset
```

The user sends their selected skills to the Recommendation Service.

The Recommendation Service currently uses its own PostgreSQL database containing the course data.

---

## 4. User Input

The frontend/API Gateway should send:

```json
{
  "skills": [
    "HTML and CSS",
    "JavaScript",
    "React (Web Framework)"
  ],
  "category": "Computer Science",
  "sub_category": "Mobile and Web Development",
  "limit": 5
}
```

### Fields

| Field          | Required | Description                       |
| -------------- | -------- | --------------------------------- |
| `skills`       | Yes      | Skills selected by the user       |
| `category`     | No       | User-selected course category     |
| `sub_category` | No       | User-selected sub-category        |
| `limit`        | No       | Maximum number of recommendations |

---

## 5. API Endpoint

```text
POST /api/v1/recommendations
```

Local URL:

```text
http://127.0.0.1:8000/api/v1/recommendations
```

---

## 6. Recommendation Logic

The service processes recommendations in this order:

```text
User Skills
     |
     v
Normalize Skills
     |
     v
Category Filter
     |
     v
Sub-Category Filter
     |
     v
Exact Skill Matching
     |
     v
Remove courses with 0 matches
     |
     v
Count matched skills
     |
     v
Quality Score
     |
     v
Rank Courses
```

Ranking priority:

1. Number of matched skills
2. Quality score

Quality score is based on:

```text
Rating × log1p(Number of viewers)
```

Therefore, a course matching more user skills is prioritized first. Rating and viewer count are used when courses have the same match count.

---

## 7. Response

Example response:

```json
[
  {
    "Title": "Meta React Native Specialization",
    "Short Intro": "...",
    "Category": "Computer Science",
    "Sub-Category": "Mobile and Web Development",
    "Skills": [
      "web_development",
      "react_(web_framework)",
      "html_and_css",
      "mobile_development",
      "javascript"
    ],
    "Instructors": "...",
    "Rating": 4.8,
    "Number of viewers": 564,
    "match_count": 3,
    "quality_score": 0.515
  }
]
```

The important fields for integration are:

```text
Title
Category
Sub-Category
Skills
Rating
Number of viewers
match_count
quality_score
```

---

## 8. PostgreSQL

Current database configuration:

```text
Database : recommendation_db
Username : postgres
Password : postgres
Host     : localhost
Port     : 5432
```

The service currently gets course information from its PostgreSQL database.

The course data includes:

```text
Title
Short Intro
Category
Sub-Category
Skills
Instructors
Rating
Number of viewers
```

---

## 9. Important Integration Point

### Current implementation

```text
Frontend
   |
   | User selected skills
   v
API Gateway
   |
   v
Recommendation Service
   |
   v
Recommendation result
```

The Recommendation Service currently maintains its own course dataset/database.

### Future integration

The Course Service will eventually become the source of course information.

The exact integration between Course Service and Recommendation Service is still to be decided.

Possible approaches include:

```text
Course Service → Kafka → Recommendation Service
```

or

```text
Recommendation Service → Course Service API
```

For now, the Recommendation Service can be integrated and tested using its existing PostgreSQL course data.

---

## 10. What the API Gateway / Frontend Needs to Do

The frontend needs to collect the user's selected skills and optionally their category and sub-category.

It then sends them to:

```text
POST /api/v1/recommendations
```

The Recommendation Service returns the recommended courses.

The API Gateway can forward this response to the frontend.

---

## 11. Current Scope

This service currently handles:

* Recommendations based on user-selected skills
* Category filtering
* Sub-category filtering

The second recommendation scenario will be implemented later:

```text
Courses already watched/completed
            |
            v
Recommendation Service
            |
            v
Personalized recommendations
```

That functionality will depend on user activity/progress data from the other microservices.

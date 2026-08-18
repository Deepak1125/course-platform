from math import log1p
import pandas as pd
def normalize_skill(skill: str) -> str:
    return (
        skill.strip()
        .lower()
        .replace("&", "and")
        .replace("/", " ")
        .replace("-", " ")
        .replace(" ", "_")
    )
class RecommendationEngine:

    def __init__(self):
        pass

    def _filter_courses(
        self,
        df,
        category=None,
        sub_category=None,
    ):

        print(f"\nTotal Dataset : {len(df)}")

        if not category:
            print("No Category Provided")
            print("Using Entire Dataset")
            return df.reset_index(drop=True)

        category_df = df[
            df["Category"].str.lower().str.strip()
            == category.lower().strip()
        ]

        print(f"Category Matches : {len(category_df)}")

        if category_df.empty:
            print("Category not found")
            print("Using Entire Dataset")
            return df.reset_index(drop=True)

        if not sub_category:
            print("Using Category Only")
            return category_df.reset_index(drop=True)

        sub_category_df = category_df[
            category_df["Sub-Category"]
            .str.lower()
            .str.strip()
            == sub_category.lower().strip()
        ]

        print(
            f"Category + Sub-Category Matches : {len(sub_category_df)}"
        )

        if not sub_category_df.empty:
            print("Using Category + Sub-Category")
            return sub_category_df.reset_index(drop=True)

        print("Sub-Category not found")
        print("Falling back to Category Only")

        return category_df.reset_index(drop=True)

    def _prepare_user_skills(self, skills):
        return [normalize_skill(skill) for skill in skills]

    def _compute_match_count(
        self,
        df,
        user_skills,
    ):

        user_skill_set = set(user_skills)

        print("\nUser Skills:")
        print(user_skill_set)

        print("\nSample Skills from DB:")
        print(df["Skills"].head())

        df["match_count"] = df["Skills"].apply(
            lambda course_skills: len(
                user_skill_set.intersection(course_skills)
            )
        )

        print("\nTop Skill Matches:")
        print("\nUSER SKILLS:")
        print(user_skills)

        print("\nFIRST 10 COURSE SKILLS:")
        for skills in df["Skills"].head(10):
            print(skills)
        print(
            df[
                [
                    "Title",
                    "match_count",
                    "Skills",
                ]
            ]
            .sort_values(
                by="match_count",
                ascending=False,
            )
            .head(10)
            .to_string(index=False)
        )

        return df

    def _compute_quality_score(self, df):

        df["quality_score"] = (
            df["Rating"]
            * df["Number of viewers"].apply(log1p)
        )

        max_quality = df["quality_score"].max()

        if max_quality > 0:
            df["quality_score"] = (
                df["quality_score"] / max_quality
            )

        return df

    def _rank_courses(
        self,
        df,
        limit,
    ):

        # Ignore courses with no skill match
        df = df[df["match_count"] > 0]

        return (
            df.sort_values(
                by=[
                    "match_count",
                    "quality_score",
                ],
                ascending=False,
            )
            .head(limit)
        )

    def recommend_courses(
        self,
        df,
        skills,
        category=None,
        sub_category=None,
        limit=5,
    ):

        # Copy dataframe
        df = df.copy()

        # Filter courses
        df = self._filter_courses(
            df,
            category,
            sub_category,
        )

        print(f"Candidate Courses : {len(df)}")

        if df.empty:
            return []

        # Normalize user skills
        user_skills = self._prepare_user_skills(
            skills
        )

        print(f"User Skills : {user_skills}")

        # Compute skill matches
        df = self._compute_match_count(
            df,
            user_skills,
        )

        # Compute quality score
        df = self._compute_quality_score(df)

        # Rank courses
        df = self._rank_courses(
            df,
            limit,
        )

        # Return recommendations
        return df[
            [
                "Title",
                "Short Intro",
                "Category",
                "Sub-Category",
                "Skills",
                "Instructors",
                "Rating",
                "Number of viewers",
                "match_count",
                "quality_score",
            ]
        ].to_dict(orient="records")
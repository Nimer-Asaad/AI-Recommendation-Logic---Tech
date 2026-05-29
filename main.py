from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


DATA_PATH = Path("raw_skills.csv")
OUTPUT_PATH = Path("outputs/recommendations.csv")
TOP_N = 3


def load_dataset() -> pd.DataFrame:
    print("Loading dataset...")
    return pd.read_csv(DATA_PATH)


def get_user_input() -> list[str]:
    print("Taking user input...")
    while True:
        raw_input_text = input(
            "Enter at least 3 skills or interests, separated by commas: "
        )
        skills = [item.strip().lower() for item in raw_input_text.split(",") if item.strip()]

        if len(skills) >= 3:
            return skills

        print("Please enter at least 3 skills or interests.")


def build_user_profile(user_inputs: list[str]) -> str:
    return " ".join(user_inputs)


def calculate_similarity(dataset: pd.DataFrame, user_profile: str) -> pd.Series:
    # TF-IDF converts the role descriptions and user profile into numerical vectors.
    print("Vectorizing text...")

    role_text = dataset["required_skills"].fillna("").astype(str).tolist()
    corpus = role_text + [user_profile]

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(corpus)

    # Cosine similarity measures how closely the user profile matches each role.
    print("Calculating similarity...")
    user_vector = tfidf_matrix[-1]
    role_vectors = tfidf_matrix[:-1]
    similarity_scores = cosine_similarity(user_vector, role_vectors).flatten()

    return pd.Series(similarity_scores, index=dataset.index, name="similarity_score")


def generate_recommendations(dataset: pd.DataFrame, similarity_scores: pd.Series, top_n: int = TOP_N) -> pd.DataFrame:
    # Top-N recommendation keeps only the highest scoring roles for the user.
    print("Ranking recommendations...")
    ranked_roles = dataset.copy()
    ranked_roles["similarity_score"] = similarity_scores
    ranked_roles = ranked_roles.sort_values(by="similarity_score", ascending=False)

    return ranked_roles.head(top_n)


def save_recommendations(recommendations: pd.DataFrame) -> None:
    print("Saving output...")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    recommendations.to_csv(OUTPUT_PATH, index=False)


def display_recommendations(recommendations: pd.DataFrame) -> None:
    print("\nTop 3 Recommended Career Paths\n")
    print("=" * 34)
    for rank, (_, row) in enumerate(recommendations.iterrows(), start=1):
        score_percentage = row["similarity_score"] * 100
        print(f"{rank}. {row['role_title']}")
        print(f"   Similarity Score: {score_percentage:.2f}%")
        print(f"   Matching Skills: {row['required_skills']}")
        print(f"   Description: {row['short_description']}\n")


def main() -> None:
    dataset = load_dataset()
    user_inputs = get_user_input()
    user_profile = build_user_profile(user_inputs)
    similarity_scores = calculate_similarity(dataset, user_profile)
    top_recommendations = generate_recommendations(dataset, similarity_scores)
    display_recommendations(top_recommendations)
    save_recommendations(top_recommendations)
    print("Recommendation process completed successfully.")


if __name__ == "__main__":
    main()

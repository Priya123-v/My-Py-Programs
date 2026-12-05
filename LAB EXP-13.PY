
import pandas as pd
import re

# Create sample study materials
data = {
    "Topic": [
        "Python Programming",
        "Data Structures",
        "Artificial Intelligence",
        "Database Management",
        "Computer Networks"
    ],
    "Concept": [
        "Functions",
        "Stack",
        "Machine Learning",
        "SQL",
        "TCP IP"
    ],
    "Explanation": [
        "Functions are reusable blocks of Python code.",
        "Stack follows Last In First Out (LIFO).",
        "Machine Learning allows computers to learn from data.",
        "SQL is used to manage and retrieve database records.",
        "TCP IP is a communication protocol used in networks."
    ],
    "Keywords": [
        "python function reusable code",
        "stack data structure LIFO",
        "AI machine learning data",
        "database SQL queries",
        "network TCP IP protocol"
    ],
    "Quiz_Question": [
        "What is a function in Python?",
        "What is the principle of Stack?",
        "What is Machine Learning?",
        "What is SQL used for?",
        "What is TCP IP?"
    ],
    "Difficulty": [
        "Easy", "Easy", "Medium", "Easy", "Medium"
    ],
    "Answer": [
        "A reusable block of code.",
        "Last In First Out.",
        "Learning from data.",
        "Managing databases.",
        "Network communication protocol."
    ]
}

# Create CSV file
pd.DataFrame(data).to_csv(
    "experiment_13_study_materials.csv", index=False
)

# Read CSV file
df = pd.read_csv("experiment_13_study_materials.csv")

# Tokenize text
def tokenize(text):
    return set(re.findall(r"[a-zA-Z]+", str(text).lower()))

# Retrieve study material
def retrieve_material(query):
    query_words = tokenize(query)
    scores = []

    for _, row in df.iterrows():
        searchable_text = " ".join([
            row["Topic"],
            row["Concept"],
            row["Explanation"],
            row["Keywords"]
        ])

        material_words = tokenize(searchable_text)

        score = len(query_words & material_words) / max(len(query_words), 1)
        scores.append(score)

    best_index = scores.index(max(scores))

    if scores[best_index] == 0:
        return None, 0

    return df.iloc[best_index], scores[best_index]

# Study assistant
def study_assistant(query):
    material, score = retrieve_material(query)

    if material is None:
        print("No matching material found. Try another concept.")
        return

    print("\n----- PERSONALIZED STUDY NOTES -----")
    print("Topic       :", material["Topic"])
    print("Concept     :", material["Concept"])
    print("Explanation :", material["Explanation"])
    print("Match score :", round(score * 100, 2), "%")

    print("\n----- QUICK QUIZ -----")
    print("Question    :", material["Quiz_Question"])
    print("Difficulty  :", material["Difficulty"])
    print("Answer      :", material["Answer"])

# Main program
print("Available concepts:", ", ".join(df["Concept"].tolist()))

query = input("\nEnter a topic or concept to study: ")

study_assistant(query)

print("\nStudy assistant session completed.")
print("Note: Matching is based on CSV keyword overlap, not a live Generative AI model.")

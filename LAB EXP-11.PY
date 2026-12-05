
import pandas as pd

# Create sample dataset
data = {
    "Example_ID": [1, 2, 3, 4],
    "Role": ["Customer Support", "Analyst", "Teacher", "Manager"],
    "Task": ["Sentiment Analysis", "Priority Classification",
             "Sentiment Analysis", "Email Drafting"],
    "Technique": ["Zero-Shot", "One-Shot", "Few-Shot", "Zero-Shot"],
    "Input_Text": [
        "Excellent service and quick response",
        "The server is unavailable",
        "Poor quality and slow service",
        "Please send the project file"
    ],
    "Example_Input": ["Great service", "Server stopped", "", ""],
    "Example_Output": ["Positive", "High", "", ""]
}

# Create and read CSV
pd.DataFrame(data).to_csv(
    "experiment_11_prompting_techniques.csv", index=False
)

df = pd.read_csv("experiment_11_prompting_techniques.csv")

# Sentiment words
positive_words = {
    "quick", "perfectly", "excellent", "helpful",
    "love", "early", "great"
}

negative_words = {
    "poor", "dull", "stopped", "broken",
    "slow", "unavailable"
}

# Sentiment analysis
def sentiment_demo(sentence):
    words = set(
        sentence.lower().replace(".", "").replace(",", "").split()
    )

    score = len(words & positive_words) - len(words & negative_words)

    return "Positive" if score > 0 else "Negative" if score < 0 else "Neutral"


# Construct prompt
def construct_prompt(row):
    role = row["Role"]
    task = row["Task"]
    text = row["Input_Text"]
    technique = row["Technique"]

    if technique == "Zero-Shot":
        return f"You are a {role}. {task}: {text}"

    if technique == "One-Shot":
        return (
            f"You are a {role}. {task}. Example: "
            f"{row['Example_Input']} -> {row['Example_Output']}. "
            f"New input: {text}"
        )

    if technique == "Few-Shot":
        return (
            f"You are a {role}. {task}. Examples: "
            "Excellent service -> Positive; "
            "Poor quality -> Negative. "
            f"New input: {text}"
        )

    return f"Act as a {role}. {task}: {text}"


print("----- ROLE-BASED AND EXAMPLE-BASED PROMPTING -----")

for _, row in df.iterrows():
    prompt = construct_prompt(row)

    if "sentiment" in row["Task"].lower():
        response = sentiment_demo(row["Input_Text"])

    elif "priority" in row["Task"].lower():
        response = (
            "High" if "unavailable" in row["Input_Text"].lower()
            else "Low"
        )

    else:
        response = (
            "Suggested rewrite: Please share the project file "
            "at your earliest convenience."
        )

    print(f"\nID: {row['Example_ID']} | Technique: {row['Technique']}")
    print("Constructed prompt:", prompt)
    print("Python demonstration response:", response)

print("\nDemonstration completed. Responses use predefined Python rules, not a live LLM.")

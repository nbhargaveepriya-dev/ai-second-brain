from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def classify_complaint(text):

    text = text.lower()

    if "pothole" in text or "road damage" in text:
        category = "Road Issue"
        urgency = "high"

    elif "garbage" in text or "waste" in text:
        category = "Sanitation"
        urgency = "medium"

    elif "water leak" in text or "pipe burst" in text:
        category = "Water Supply"
        urgency = "high"

    elif "streetlight" in text or "electricity" in text:
        category = "Electricity"
        urgency = "medium"

    else:
        category = "Other"
        urgency = "low"

    return category, urgency

def check_duplicate(new_text, existing_texts):

    if not existing_texts:
        return False, None

    texts = existing_texts + [new_text]

    vectorizer = TfidfVectorizer().fit_transform(texts)
    similarity_matrix = cosine_similarity(vectorizer)

    scores = similarity_matrix[-1][:-1]

    max_score = max(scores)

    if max_score > 0.7:
        duplicate_index = scores.tolist().index(max_score)
        return True, duplicate_index

    return False, None

def calculate_priority(urgency, is_duplicate):

    if urgency == "high":
        score = 3
    elif urgency == "medium":
        score = 2
    else:
        score = 1

    if is_duplicate:
        score += 2

    if score >= 5:
        return "critical"
    elif score >= 3:
        return "high"
    else:
        return "normal"
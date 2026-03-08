from fastapi import FastAPI
from models import Complaint
from firebase_config import db
from ai_processor import classify_complaint
from ai_processor import classify_complaint, check_duplicate
from ai_processor import calculate_priority
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "AI Second Brain API Running"}


@app.post("/complaint")
def create_complaint(complaint: Complaint):

    data = complaint.dict()

    category, urgency = classify_complaint(data["text"])

    data["category"] = category
    data["urgency"] = urgency

    complaints_ref = db.collection("complaints").stream()

    existing_texts = []
    docs = []

    for doc in complaints_ref:
        d = doc.to_dict()
        existing_texts.append(d["text"])
        docs.append(doc.id)

    is_duplicate, duplicate_index = check_duplicate(data["text"], existing_texts)

    if is_duplicate:
        data["duplicate"] = True
        data["duplicate_of"] = docs[duplicate_index]
    else:
        data["duplicate"] = False
        data["duplicate_of"] = None
    priority = calculate_priority(urgency, data["duplicate"])
    data["priority"] = priority

    db.collection("complaints").add(data)

    return {
        "status": "success",
        "category": category,
        "urgency": urgency,
        "duplicate": data["duplicate"]
    }


@app.get("/complaints")
def get_complaints():

    complaints_ref = db.collection("complaints").stream()

    complaints = []

    for doc in complaints_ref:
        complaints.append(doc.to_dict())

    return complaints
@app.post("/complaint")
def create_complaint(complaint: Complaint):

    try:
        data = complaint.dict()

        db.collection("complaints").add(data)

        return {
            "status": "success",
            "message": "Complaint stored successfully"
        }

    except Exception as e:
        return {"error": str(e)}
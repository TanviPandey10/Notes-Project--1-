import joblib

# Load saved model and vectorizer
model = joblib.load("model_vectorizer/model.pkl")
vectorizer = joblib.load("model_vectorizer/vectorizer.pkl")

print("🧠 Note Quality Predictor")
print("Type your note below and press Enter.\n")

# Take input from user
note = input("📝 Your Note: ")

# Vectorize and predict
note_vec = vectorizer.transform([note])
predicted_quality = model.predict(note_vec)[0]

print(f"\n🔮 Predicted Quality Score: {predicted_quality:.2f}")

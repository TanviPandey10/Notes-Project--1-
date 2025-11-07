import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import joblib

print("🆕 Running updated version with fallback logic")
print("✅ Starting training...")

# Load dataset
df = pd.read_csv("notes_quality_500.csv")
df.columns = df.columns.str.strip()  # Clean column names
print(f"📊 Loaded dataset with {len(df)} rows")
print("🧾 Columns in dataset:", df.columns.tolist())

# Find text column (case-insensitive)
text_column_candidates = ["text", "notes", "content", "body"]
text_column = next(
    (col for col in df.columns if col.lower() in [c.lower() for c in text_column_candidates]),
    None
)

if not text_column:
    raise ValueError(f"❌ Could not find a text column. Expected one of: {text_column_candidates}")

# Find quality column (case-insensitive)
quality_column_candidates = ["quality", "qualityscore", "score"]
quality_column = next(
    (col for col in df.columns if col.lower() in [c.lower() for c in quality_column_candidates]),
    None
)

if not quality_column:
    raise ValueError(f"❌ Could not find a quality column. Expected one of: {quality_column_candidates}")

# Prepare features and labels
X = df[text_column]
y = df[quality_column]

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("✂️ Data split complete")

# Vectorize text
vectorizer = TfidfVectorizer(stop_words='english')
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)
print("🧠 Vectorization complete")

# Train model
model = LinearRegression()
model.fit(X_train_vec, y_train)
print("✅ Model training complete")

# Evaluate model
y_pred = model.predict(X_test_vec)
rmse = mean_squared_error(y_test, y_pred) ** 0.5  # Manual RMSE calculation
r2 = r2_score(y_test, y_pred)
print(f"📈 RMSE: {rmse:.2f}")
print(f"📊 R² Score: {r2:.2f}")
import matplotlib.pyplot as plt

# Predicted vs Actual
plt.figure(figsize=(8, 6))
plt.scatter(y_test, y_pred, alpha=0.6, color='teal')
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--')  # Ideal line
plt.xlabel("Actual Quality Score")
plt.ylabel("Predicted Quality Score")
plt.title("📊 Predicted vs Actual Quality")
plt.grid(True)
plt.tight_layout()
plt.show()
# Residuals
residuals = y_test - y_pred
plt.figure(figsize=(8, 6))
plt.scatter(y_pred, residuals, alpha=0.6, color='orange')
plt.axhline(y=0, color='gray', linestyle='--')
plt.xlabel("Predicted Quality Score")
plt.ylabel("Residual (Actual - Predicted)")
plt.title("📉 Residual Plot")
plt.grid(True)
plt.tight_layout()
plt.show()


# Save model and vectorizer
joblib.dump(model, "quality_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")
print("💾 Model and vectorizer saved successfully!")




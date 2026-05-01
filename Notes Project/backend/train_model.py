 import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import joblib

print("🆕 Running Random Forest version")
print("✅ Starting training...")

# Load dataset
df = pd.read_csv("notes_quality_500.csv")
df.columns = df.columns.str.strip()
print(f"📊 Loaded dataset with {len(df)} rows")
print("🧾 Columns in dataset:", df.columns.tolist())

# Find text column
text_column_candidates = ["text", "notes", "content", "body"]
text_column = next(
    (col for col in df.columns if col.lower() in [c.lower() for c in text_column_candidates]),
    None
)

if not text_column:
    raise ValueError("❌ Text column not found")

# Find quality column
quality_column_candidates = ["quality", "qualityscore", "score"]
quality_column = next(
    (col for col in df.columns if col.lower() in [c.lower() for c in quality_column_candidates]),
    None
)

if not quality_column:
    raise ValueError("❌ Quality column not found")

# Prepare data
X = df[text_column]
y = df[quality_column]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print("✂️ Data split complete")

# Vectorization
vectorizer = TfidfVectorizer(stop_words='english')
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)
print("🧠 Vectorization complete")

# 🔥 Random Forest Model
model = RandomForestRegressor(
    n_estimators=100,     # number of trees
    max_depth=None,       # tree depth (None = full)
    random_state=42,
    n_jobs=-1             # use all CPU cores
)

model.fit(X_train_vec, y_train)
print("✅ Random Forest training complete")

# Evaluation
y_pred = model.predict(X_test_vec)

rmse = mean_squared_error(y_test, y_pred) ** 0.5
r2 = r2_score(y_test, y_pred)

print(f"📈 RMSE: {rmse:.2f}")
print(f"📊 R² Score: {r2:.2f}")

# 📊 Predicted vs Actual
plt.figure(figsize=(8, 6))
plt.scatter(y_test, y_pred, alpha=0.6)
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--')
plt.xlabel("Actual Quality Score")
plt.ylabel("Predicted Quality Score")
plt.title("📊 Predicted vs Actual Quality (Random Forest)")
plt.grid(True)
plt.tight_layout()
plt.show()

# 📉 Residual Plot
residuals = y_test - y_pred
plt.figure(figsize=(8, 6))
plt.scatter(y_pred, residuals, alpha=0.6)
plt.axhline(y=0, linestyle='--')
plt.xlabel("Predicted Quality Score")
plt.ylabel("Residual (Actual - Predicted)")
plt.title("📉 Residual Plot (Random Forest)")
plt.grid(True)
plt.tight_layout()
plt.show()

# Save
joblib.dump(model, "quality_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print("💾 Random Forest model saved successfully!")


from pathlib import Path
import joblib
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from preprocess import load_dataset
ROOT = Path(__file__).resolve().parent
MODEL_DIR = ROOT / "models"; MODEL_DIR.mkdir(exist_ok=True)
df = load_dataset()
X_train, X_test, y_train, y_test = train_test_split(df.message, df.target, test_size=0.2, random_state=42, stratify=df.target)
pipeline = Pipeline([("tfidf", TfidfVectorizer(lowercase=True, strip_accents="unicode", ngram_range=(1,2), max_df=0.98, sublinear_tf=True)), ("model", LogisticRegression(max_iter=2500, random_state=42))])
grid = GridSearchCV(pipeline, {"model__C":[0.5,1.0,2.0,4.0], "model__class_weight":[None,"balanced"]}, scoring="f1", cv=5, n_jobs=-1)
grid.fit(X_train, y_train)
joblib.dump(grid.best_estimator_.named_steps["model"], MODEL_DIR / "spam_detection_model.pkl")
joblib.dump(grid.best_estimator_.named_steps["tfidf"], MODEL_DIR / "tfidf_vectorizer.pkl")
print(grid.best_params_)

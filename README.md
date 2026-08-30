# Spam Message Detection ML Project

Complete college-level project classifying SMS messages as ham or spam.

## Final test metrics
Accuracy `0.9816`, precision `0.9516`, recall `0.9008`, F1 `0.9255`, ROC-AUC `0.9933`.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python train_model.py
streamlit run app/app.py
```

See `reports/`, `DEPLOYMENT.md`, and the presentation for full documentation.

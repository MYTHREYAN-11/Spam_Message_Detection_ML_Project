# Deployment Guide

## Streamlit Community Cloud
1. Upload the project to GitHub.
2. Choose New app in Streamlit Community Cloud.
3. Select branch `main` and file `app/app.py`.
4. Deploy and verify the app loads both files in `models/`.

## Local verification
```bash
pip install -r requirements.txt
streamlit run app/app.py
```
No live deployment is claimed because external deployment was not executed.

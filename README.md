# Netflix Content Analysis & Recommendation — Starter

This is a beginner-friendly starter template for building a **Netflix content analysis + simple recommendation** project.

# 🎬 Netflix Recommendation System

A **content-based recommender system** built using the Netflix dataset from Kaggle.  
It suggests similar movies/shows based on TF-IDF and cosine similarity.  
The project also has a simple **Flask web app** interface.

---

## 🚀 Features
- Exploratory Data Analysis (EDA) of Netflix dataset 📊
- Content-based recommender using **TF-IDF + cosine similarity**
- Flask web app to search a movie/show and get recommendations
- Clean, beginner-friendly code and notebook

---

## What you'll do (step-by-step)
1) Create and activate a Python virtual environment.
2) Install dependencies.
3) Download the Kaggle dataset **`netflix_titles.csv`** and place it in `data/`.
   - Dataset name on Kaggle: *Netflix Movies and TV Shows* by `shivamb`
4) Run the Jupyter notebook in `notebooks/netflix_analysis.ipynb` and follow the cells.
5) (Later) Turn the recommender into a small Flask app in `app/`.

## Folder layout
```
netflix-recommender/
├─ data/
│  └─ netflix_titles.csv           # You will add this file after download
├─ notebooks/
│  └─ netflix_analysis.ipynb       # Starter notebook
├─ app/
│  ├─ app.py                       # Flask app (placeholder for now)
│  ├─ templates/
│  │  └─ index.html
│  └─ static/
│     └─ style.css
├─ requirements.txt
└─ .gitignore
```

## Setup (copy-paste commands)

### 1) Create a virtual environment
**Windows (PowerShell):**
```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Mac/Linux:**
```
python3 -m venv .venv
source .venv/bin/activate
```

### 2) Upgrade pip and install packages
```
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3) Add the dataset
- Download `netflix_titles.csv` from Kaggle (*Netflix Movies and TV Shows*).
- Move the file to the `data/` folder.

### 4) Run the notebook
```
jupyter notebook notebooks/netflix_analysis.ipynb
```
- In the notebook, run cells top-to-bottom.

### 5) (Later) Run the Flask app
```
cd app
python app.py
```
Visit http://127.0.0.1:5000

## Notes
- Keep changes small and test often.
- Commit frequently with messages like `git commit -m "Add EDA for top genres"`.
- Update the README with what *you* learned and screenshots.

---
© You. Built as a learning project.

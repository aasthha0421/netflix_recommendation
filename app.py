from flask import Flask, render_template, request
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Load the prepared dataset
df = pd.read_csv("C:/Users/Aastha Singh/.vscode/Downloads/netflix-recommender-starter/netflix-recommender-starter/data/netflix_prepared.csv")

# TF-IDF Vectorization
vectorizer = TfidfVectorizer(stop_words='english')
tfidf_matrix = vectorizer.fit_transform(df['combined'])

# Cosine similarity
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

# Title → index mapping
indices = pd.Series(df.index, index=df['title']).drop_duplicates()

# Recommender function
def recommend(title, num=5):
    if title not in indices:
        return ["❌ Title not found in dataset"]
    idx = indices[title]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:num+1]
    recs = [df['title'].iloc[i[0]] for i in sim_scores]
    return recs

@app.route("/", methods=["GET", "POST"])
def index():
    recs = []
    query = ""
    if request.method == "POST":
        query = request.form.get("movie", "").strip()
        print("🔍 User searched for:", query)
        if query:
            recs = recommend(query)
            print("✅ Recommendations:", recs) 
    return render_template("index.html", recs=recs, query=query) 

if __name__ == "__main__":
    print("✅ Flask is starting now...")
    app.run(host="127.0.0.1", port=5000, debug=True)
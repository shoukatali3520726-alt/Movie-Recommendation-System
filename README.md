# 🎬 Movie Recommendation System

A Machine Learning-based Movie Recommendation System that suggests similar movies based on the user's selected movie using **Content-Based Filtering** and **Cosine Similarity**.

The application uses the **TMDB API** to fetch movie posters, ratings, release dates, and descriptions.

## 🚀 Live Demo

Coming Soon!

## ✨ Features

- Search and select movies from the TMDB 5000 dataset.
- Recommend top 5 similar movies.
- Content-Based Movie Recommendation.
- CountVectorizer for text feature extraction.
- Porter Stemmer for text preprocessing.
- Cosine Similarity for measuring movie similarity.
- TMDB API integration for movie posters and details.
- Interactive Streamlit interface.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- NLTK
- Streamlit
- TMDB API
- Pickle

## 📂 Project Structure

```text
Movie-Recommendation-System/
│
├── app.py
├── movies.pkl
├── similarity.pkl
├── proj.ipynb
├── requirements.txt
│
├── tmdb_5000_movies.csv
├── tmdb_5000_credits.csv
│
└── .streamlit/
    └── secrets.toml
```

**Note:** The `secrets.toml` file is excluded from GitHub for API key security.

## ⚙️ Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/shoukatali3520726-alt/Movie-Recommendation-System.git
```

### 2. Open Project Directory

```bash
cd Movie-Recommendation-System
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure TMDB API Key

Create a `.streamlit` folder and a `secrets.toml` file inside it.

Add your TMDB API key:

```toml
TMDB_API_KEY = "YOUR_TMDB_API_KEY"
```

### 5. Run Application

```bash
streamlit run app.py
```

## 🧠 How It Works

1. Movie information is collected from the TMDB 5000 dataset.
2. Movie overviews, genres, keywords, cast, and directors are combined into tags.
3. Text data is preprocessed using Porter Stemming.
4. CountVectorizer converts text into numerical vectors.
5. Cosine Similarity calculates similarities between movies.
6. The system recommends the top 5 most similar movies.
7. TMDB API fetches posters and additional movie information.

## 🎥 API

Movie information and posters are provided by [The Movie Database (TMDB)](https://www.themoviedb.org/).

This product uses the TMDB API but is not endorsed or certified by TMDB.

## 👨‍💻 Author

**Shoukat Ali**

Aspiring AI / Machine Learning Engineer

GitHub: [shoukatali3520726-alt](https://github.com/shoukatali3520726-alt)

---

⭐ If you like this project, consider giving it a star!

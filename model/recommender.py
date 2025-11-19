import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class MovieRecommender:
    def __init__(self, data_path):
        self.movies = pd.read_csv(data_path)
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self._prepare()

    def _prepare(self):
        # Replace missing values with empty strings
        self.movies['cast'] = self.movies['cast'].fillna('')
        self.movies['crew'] = self.movies['crew'].fillna('')

        # Combine 'cast' and 'crew' into a new column 'tags'
        self.movies['tags'] = self.movies['cast'] + " " + self.movies['crew']

        # Create TF-IDF matrix
        self.tfidf_matrix = self.vectorizer.fit_transform(self.movies['tags'])

        # Compute cosine similarity matrix
        self.similarity_matrix = cosine_similarity(self.tfidf_matrix, self.tfidf_matrix)

    def recommend(self, movie_title, n=5):
        if movie_title not in self.movies['title'].values:
            return []

        idx = self.movies[self.movies['title'] == movie_title].index[0]
        scores = list(enumerate(self.similarity_matrix[idx]))
        scores = sorted(scores, key=lambda x: x[1], reverse=True)
        top_indices = [i[0] for i in scores[1:n+1]]
        return self.movies['title'].iloc[top_indices].tolist()

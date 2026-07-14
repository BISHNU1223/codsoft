import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Sample dataset (you can expand this list)
data = {
    'title': ['Movie1', 'Movie2', 'Movie3', 'Movie4', 'Movie5'],
    'genre': ['Action Adventure', 'Romance Drama', 'Action Thriller', 'Comedy Romance', 'Sci-Fi Action']
}
df = pd.DataFrame(data)

# Step 1: Convert text (genre) into numerical vectors
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(df['genre'])

# Step 2: Calculate similarity between all movies
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

# Step 3: Recommendation function
def recommend(movie_title, top_n=3):
    if movie_title not in df['title'].values:
        return ["Movie not found in dataset."]
    
    idx = df[df['title'] == movie_title].index[0]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:top_n+1]  # skip itself, show top N
    
    movie_indices = [i[0] for i in sim_scores]
    return df['title'].iloc[movie_indices].tolist()

# Step 4: User interaction
print("🎬 Welcome to Movie Recommendation System!")
print("Available movies:", ", ".join(df['title'].values))

while True:
    user_input = input("\nEnter a movie title (or type 'exit' to quit): ")
    if user_input.lower() == 'exit':
        print("Goodbye! 👋")
        break
    recommendations = recommend(user_input, top_n=3)
    print("Recommended movies for you:", recommendations)
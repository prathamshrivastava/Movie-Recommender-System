import streamlit as st
import pickle

def recommend(movie_title, df):
    
    movie_index = df[df['title'] == movie_title].index[0]
    distances = similarity[movie_index]
    
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(df.iloc[i[0]].title)
    
    return recommended_movies 


movies_df = pickle.load(open('movies.pkl','rb')) 
similarity = pickle.load(open('similarity.pkl','rb'))

st.title('Movie Recommender System')

selected_movie_name = st.selectbox(
    "Select your Movie to find similar Recommendation",
    movies_df['title'].values
)

if st.button('Recommend'):
 
    recommendations = recommend(selected_movie_name, movies_df)
    for i in recommendations:
        st.write(i)
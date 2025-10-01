import streamlit as st
import pandas as pd
import pickle
import requests


def fetch_poster(title):
    api_key = "13368051"  # Replace with your actual OMDb API key
    response = requests.get(f"http://www.omdbapi.com/?t={title}&apikey={13368051}")
    data = response.json()

    # Check if movie is found
    if data.get('Response') == 'True':
        poster_url = data.get('Poster')
        # Sometimes the poster might be "N/A"
        if poster_url and poster_url != "N/A":
            return poster_url
        else:
            return "https://via.placeholder.com/500x750?text=No+Poster"
    else:
        return "https://via.placeholder.com/500x750?text=Movie+Not+Found"


def recommend(movie):
    movie_index=movies[movies["title"]==movie].index[0]
    distances=similarity[movie_index]
    movies_list=sorted(list(enumerate(distances)),reverse=True, key=lambda x:x[1])[1:6]

    recommended_movies=[]
    recommended_movies_posters=[]
    for i in movies_list:
        title = movies.iloc[i[0]].title

        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(title))
    return recommended_movies,recommended_movies_posters




movies_dict=pickle.load(open("movies_dict.pkl","rb"))
movies=pd.DataFrame(movies_dict)


similarity=pickle.load(open("similarity.pkl","rb"))

st.title("Movie Recommender System")

selected_movie_name= st.selectbox("know your next movie",movies["title"].values)

if st.button('recommend'):
    names,posters=recommend(selected_movie_name)

    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(names[0])
        st.image(posters[0])
    with col2:
        st.text(names[1])
        st.image(posters[1])
    with col3:
        st.text(names[2])
        st.image(posters[2])
    with col4:
        st.text(names[3])
        st.image(posters[3])
    with col5:
        st.text(names[4])
        st.image(posters[4])



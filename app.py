# Install dependencies as needed:
# pip install kagglehub[pandas-datasets]
import kagglehub
import pandas as pd
import streamlit as st
import plotly.express as px
import os

@st.cache_data

def load_data():
    path = kagglehub.dataset_download("ahmedosamamath/imdb-dataset")
    # Use os.path.join for cross-platform compatibility
    base_path = os.path.join(path, "imdb_datasets")
    
    # Example: Loading only what you likely need first to save RAM
    # You might want to use nrows=1000 for testing!
    basics = pd.read_csv(os.path.join(base_path, "title.basics.csv"))
    ratings = pd.read_csv(os.path.join(base_path, "title.ratings.csv"))
    
    return basics, ratings

imdb_title_basics, imdb_title_ratings = load_data()

st.title("IMDb Data Explorer")
st.write(imdb_title_basics.head())

st.sidebar.header("Filtros")

ano = sorted(imdb_title_basics['startYear'].unique())
ano_selecionado = st.sidebar.multiselect("Ano", ano, default=ano)


# title.basics.tsv.gz
#     tconst (string) - alphanumeric unique identifier of the title
#     titleType (string) – the type/format of the title (e.g. movie, short, tvseries, tvepisode, video, etc)
#     primaryTitle (string) – the more popular title / the title used by the filmmakers on promotional materials at the point of release
#     originalTitle (string) - original title, in the original language
#     isAdult (boolean) - 0: non-adult title; 1: adult title
#     startYear (YYYY) – represents the release year of a title. In the case of TV Series, it is the series start year
#     endYear (YYYY) – TV Series end year. '\N' for all other title types
#     runtimeMinutes – primary runtime of the title, in minutes
#     genres (string array) – includes up to three genres associated with the title


# title.ratings.tsv.gz
#     tconst (string) - alphanumeric unique identifier of the title
#     averageRating – weighted average of all the individual user ratings
#     numVotes - number of votes the title has received

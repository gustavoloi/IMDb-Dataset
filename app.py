# Install dependencies as needed:
# pip install kagglehub[pandas-datasets]
import kagglehub
import pandas as pd
import streamlit as st

file_path = kagglehub.dataset_download("ahmedosamamath/imdb-dataset")

imdb_names_basics       = pd.read_csv(f"{file_path}\\imdb_datasets\\name.basics.csv")
imdb_title_akas         = pd.read_csv(f"{file_path}\\imdb_datasets\\title.akas.csv")
imdb_title_basics       = pd.read_csv(f"{file_path}\\imdb_datasets\\title.basics.csv")
imdb_title_crew         = pd.read_csv(f"{file_path}\\imdb_datasets\\title.crew.csv")
imdb_title_episode      = pd.read_csv(f"{file_path}\\imdb_datasets\\title.episode.csv")
imdb_title_principals   = pd.read_csv(f"{file_path}\\imdb_datasets\\title.principals.csv")
imdb_title_ratings      = pd.read_csv(f"{file_path}\\imdb_datasets\\title.ratings.csv")

print("imdb_names_basics:", imdb_names_basics.head())
print("imdb_title_akas:", imdb_title_akas.head())
print("imdb_title_basics:", imdb_title_basics.head())
print("imdb_title_crew:", imdb_title_crew.head())
print("imdb_title_episode:", imdb_title_episode.head())
print("imdb_title_principals:", imdb_title_principals.head())
print("imdb_title_ratings:", imdb_title_ratings.head())

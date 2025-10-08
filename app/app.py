from pathlib import Path
import sys
project_folder = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_folder))


import streamlit as st
from pipeline.pipeline import AnimeRecommendationPipeline

from dotenv import load_dotenv, find_dotenv

_ = load_dotenv(find_dotenv(),override=True)

st.set_page_config(page_title="Anime Recommender",layout="wide")

@st.cache_resource
def init_pipeline():
    return AnimeRecommendationPipeline()
    return
pipeline = init_pipeline()

st.title("Anime Recommender System")

query = st.text_input("Enter your anime prefernces eg. : light hearted anime with school settings")
if query:
    with st.spinner("Fetching recommendations for you....."):
        response = pipeline.recommend(query)
        st.markdown("### Recommendations")
        st.write(response)




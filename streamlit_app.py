"""Wine Recommendation System: Streamlit front-end.

A runnable version of the Streamlit section at the end of the Colab export (app.py).
Expects the Kaggle "Wine Reviews" dataset at data/winemag-data-130k-v2.csv.

    streamlit run streamlit_app.py
"""
from pathlib import Path

import pandas as pd
import streamlit as st

DATA_PATH = Path(__file__).parent / "data" / "winemag-data-130k-v2.csv"


@st.cache_data
def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df = df.drop(columns=["region_2", "taster_twitter_handle"], errors="ignore")
    df["price"] = df["price"].fillna(df["price"].median())
    return df.dropna(subset=["country", "variety", "points", "description"])


def find_wines(df, country=None, variety=None, min_price=None, max_price=None,
               min_rating=None, keyword=None, num_results=5):
    out = df
    if country:
        out = out[out["country"].str.contains(country, case=False, na=False)]
    if variety:
        out = out[out["variety"].str.contains(variety, case=False, na=False)]
    if min_price:
        out = out[out["price"] >= min_price]
    if max_price:
        out = out[out["price"] <= max_price]
    if min_rating:
        out = out[out["points"] >= min_rating]
    if keyword:
        out = out[out["description"].str.contains(keyword, case=False, na=False)]
    out = out.sort_values(by="points", ascending=False).head(num_results)
    return out[["title", "country", "variety", "price", "points", "description"]]


st.set_page_config(page_title="Wine Recommender", page_icon="🍷", layout="wide")
st.title("🍷 Wine Recommendation System")
st.write("Find the perfect wine based on your preferences!")

if not DATA_PATH.exists():
    st.error(
        "Dataset not found. Download `winemag-data-130k-v2.csv` from Kaggle "
        "(Wine Reviews by zynicide) and place it in the `data/` folder."
    )
    st.stop()

df = load_data(DATA_PATH)
max_p = int(df["price"].max())

st.sidebar.header("Filter your wine preferences")
country = st.sidebar.selectbox("Country", ["Any"] + sorted(df["country"].unique().tolist()))
variety = st.sidebar.selectbox("Grape variety", ["Any"] + sorted(df["variety"].unique().tolist()))
min_price = st.sidebar.slider("Minimum price", 0, max_p, 0)
max_price = st.sidebar.slider("Maximum price", 0, max_p, max_p)
min_rating = st.sidebar.slider("Minimum rating", 80, 100, 85)
keyword = st.sidebar.text_input("Characteristics (e.g. fruity, oak, dry)")
num_results = st.sidebar.slider("Number of recommendations", 1, 10, 5)

if st.sidebar.button("Find wines"):
    country = None if country == "Any" else country
    variety = None if variety == "Any" else variety
    results = find_wines(df, country, variety, min_price, max_price, min_rating, keyword, num_results)
    if results.empty:
        st.warning("No exact match. Showing similar alternatives.")
        st.table(find_wines(df, variety=variety, min_price=min_price, max_price=max_price,
                            min_rating=min_rating, keyword=keyword))
    else:
        st.success("Here are your recommended wines:")
        st.table(results)

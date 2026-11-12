# 🍷 Wine Recommendation System: AI Clinic (Semester 2)

A personalised wine-discovery project built for the **AI Clinic** at aivancity (Semester 2, 2025). It combines **collaborative filtering**, **content-based filtering** and **sentiment analysis** of wine reviews, and has a **Streamlit** interface where users filter wines by taste and budget.

## ✨ What's inside

- **Data cleaning** of the ~130k-review Wine Enthusiast dataset (missing prices filled with the median, unused columns dropped)
- **Sentiment analysis** of tasting notes with VADER (positive / neutral / negative)
- **Collaborative filtering**:
  - item-based KNN on a taster × wine rating matrix (cosine similarity)
  - matrix factorisation with Truncated SVD and `scikit-surprise` SVD to predict ratings
- **Interactive wine finder**: filter by country, grape variety, price range, minimum rating and keywords such as "fruity" or "oak"
- **Streamlit app** (`streamlit_app.py`) wrapping the finder in a web UI

## 📁 Files

| File | Description |
|---|---|
| `wine_recommendation_system.ipynb` | Full notebook with exploration, models and experiments |
| `app.py` | Raw Colab export of the notebook (kept for reference; not runnable as-is) |
| `streamlit_app.py` | Clean, runnable Streamlit app |
| `requirements.txt` | Python dependencies |
| `data/` | Put the dataset here (not committed, ~50 MB) |

## 📦 Dataset

[Wine Reviews on Kaggle](https://www.kaggle.com/datasets/zynicide/wine-reviews). Download `winemag-data-130k-v2.csv` and place it in `data/`.

## ▶️ Run it

```bash
git clone https://github.com/rlx06/AI-clinic-S2-wine-recommendation.git
cd AI-clinic-S2-wine-recommendation
pip install -r requirements.txt
# add data/winemag-data-130k-v2.csv first
streamlit run streamlit_app.py
```

The notebook was written in Google Colab. To run it locally, change the `/content/...` paths to `data/...`. It also uses `scikit-surprise`, which needs `numpy<2`.

You can also open the repo in **GitHub Codespaces**, which starts the Streamlit app automatically.

## 🛠️ Tech stack

Python · pandas · scikit-learn · scikit-surprise · VADER Sentiment · Streamlit

---

The final submitted version of the notebook is also kept in [wine-recommendation-final](https://github.com/rlx06/wine-recommendation-final).

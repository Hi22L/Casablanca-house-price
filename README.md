# 🏠 Casablanca House Price Prediction

A machine learning project that predicts real estate prices in Casablanca, Morocco, using property listings data and a Stacking Regressor model.

---

## 📌 Problem Statement

Real estate prices in Casablanca vary significantly by neighborhood, size, and property features. This project builds a model to **predict the price (in DH) of an apartment or house** based on its characteristics — helping buyers and sellers estimate fair market value.

---

## 📊 Dataset

- **Source:** Scraped real estate listings from Casablanca
- **File:** `casablanca_houses_data.csv`
- **Key features:**
  - Surface area (m²)
  - Number of rooms, bedrooms, bathrooms
  - Neighborhood (Quartier)
  - Floor level
  - Property condition (Nouveau / Bon état / À rénover)
  - Amenities: terrace, pool, garage, elevator, garden...
  - Property age

---

## ⚙️ Approach

### Data Preprocessing
- Parsed prices from raw text (removed "DH", spaces, formatting)
- Extracted numerical features (surface, rooms, floor) from text tags using regex
- Engineered features: `price_per_m2`, `quartier_median_price_per_m2`
- Applied 1–99% winsorization to remove price outliers
- Used `ColumnTransformer` with `OneHotEncoder`, `StandardScaler`, `TfidfVectorizer`

### Models Trained
| Model | Notes |
|-------|-------|
| Linear Regression | Baseline |
| Ridge Regression | L2 regularization |
| Decision Tree Regressor | Non-linear baseline |
| **Stacking Regressor** | Best model — combines the above |

### Optimization
- `GridSearchCV` with 5-fold `KFold` cross-validation
- Optimized on **MAE (Mean Absolute Error)**

---

## 📈 Results

| Metric | Value |
|--------|-------|
| Best Model | Stacking Regressor |
| R² (test) | See `artifacts/model_comparison_LR_Ridge_DT_Stack.csv` |
| Evaluation Metric | MAE, RMSE, MAPE (%) |

---

## 🖥️ Streamlit Interface

An interactive web app (`interface_run.py`) allows users to input property details and get a predicted price instantly.

```bash
streamlit run "interface run.py"
```

---

## 🚀 How to Run

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/casablanca-house-price.git
cd casablanca-house-price

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the notebook or script
python copie_de_bienvenue_dans_colab.py

# 4. Launch the app
streamlit run "interface run.py"
```

---

## 🛠️ Libraries Used

- `pandas`, `numpy` — data manipulation
- `scikit-learn` — modeling, preprocessing, evaluation
- `joblib` — model serialization
- `streamlit` — interactive web interface
- `re` — regex feature extraction

---

## 👤 Author

**HIBA LAFKIR**  
[GitHub]([https://github.com/YOUR_USERNAME](https://github.com/Hi22L)) • [LinkedIn]([https://linkedin.com/in/YOUR_PROFILE](https://www.linkedin.com/in/hiba-lafkir-20bb97331/))

# 🍽️ Restaurant Rating Prediction

## 📌 Project Overview
This project predicts restaurant aggregate ratings using Machine Learning.  
The main goal is to analyze restaurant data and build a regression model that can predict how good a restaurant rating will be based on different features.

The project includes:
- Data Cleaning
- Exploratory Data Analysis (EDA)
- Data Visualization
- Feature Engineering
- Label Encoding
- Feature Scaling
- Model Building
- Hyperparameter Tuning
- Model Deployment using Streamlit

---

# 📂 Dataset Features

Some important features used in this project:

- Average Cost for Two
- Table Booking
- Online Delivery
- Price Range
- Votes
- Cuisines
- City

### 🎯 Target Variable
- Aggregate Rating

---

# ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

---

# 🔍 Exploratory Data Analysis (EDA)

Performed several analysis and visualizations including:

- Missing Value Analysis
- Cuisine Popularity Analysis
- Rating Distribution
- Votes Analysis
- Correlation Heatmap
- Boxplots for Outlier Detection
- Feature Relationship Analysis

---

# 🛠️ Feature Engineering

The following preprocessing steps were performed:

- Handling Missing Values
- Label Encoding for Categorical Features
- Feature Scaling using StandardScaler

---

# 🤖 Machine Learning Models Used

The following regression models were trained and evaluated:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- AdaBoost Regressor

---

# 🔧 Hyperparameter Tuning

GridSearchCV was used for hyperparameter tuning to improve model performance.

---

# ✅ Best Model

After comparing all models, **Random Forest Regressor** performed best on the dataset.

---

# 📊 Evaluation Metrics

## Mean Absolute Error (MAE)

MAE measures the average difference between actual and predicted ratings.

Simple meaning:
> On average, the model predictions are close to the actual restaurant ratings.

---

## Root Mean Squared Error (RMSE)

RMSE gives more importance to large prediction errors.

Simple meaning:
> RMSE helps detect larger mistakes that MAE may hide.

---

# 🚀 Streamlit App

The project also includes a Streamlit web application where users can:

- Enter restaurant details
- Predict restaurant rating instantly

---

# ▶️ How to Run the Project

## 1️⃣ Clone Repository

```bash
git clone <your-github-repo-link>
```

---

## 2️⃣ Install Requirements

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Run Streamlit App

```bash
streamlit run app.py
```

---

# 📁 Project Structure

```bash
Restaurant-Rating-Prediction/
│
├── app.py
├── ml_model.pickle
├── scaler.pickle
├── requirements.txt
├── README.md
├── notebook.ipynb
└── dataset.csv
```

---

# 📌 Future Improvements

- Deploy on Streamlit Cloud
- Add more restaurant features
- Improve UI design
- Try XGBoost Regressor

---

# 👨‍💻 Author

Talha Abbasi
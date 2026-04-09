# EstateIntel Pro: AI Property Valuation 🏠

An advanced **Machine Learning** application that predicts house prices with **91.8% accuracy** using a Linear Regression model. This project was built as part of my **Orange Belt** series in AI/ML development.

## 🚀 Live Demo
The application features a modern, responsive **Soft UI Dashboard** with:
- **Real-time AI Prediction:** Instant property valuation based on 5 key metrics.
- **Glassmorphism Design:** A premium user interface built with Tailwind CSS.
- **Dark/Light Mode:** Full support for system-wide aesthetic preferences.

## 🧠 The Machine Learning Model
- **Algorithm:** Linear Regression (Scikit-Learn)
- **Dataset:** USA Housing Dataset (5,000 samples)
- **Features:** - Avg. Area Income
  - House Age
  - Number of Rooms
  - Number of Bedrooms
  - Area Population
- **Performance Metrics:**
  - **MAE:** ~$82,000
  - **RMSE:** ~$102,000



## 🛠️ Tech Stack
- **Backend:** Flask (Python)
- **ML Libraries:** Pandas, Scikit-Learn, NumPy
- **Frontend:** Tailwind CSS, FontAwesome, JavaScript
- **Model Persistence:** Pickle

## 📂 Project Structure
```text
├── templates/
│   └── index.html      # Premium UI Dashboard
├── app.py              # Flask Backend & Prediction Logic
├── Predictor.ipynb     # Jupyter Notebook (EDA & Model Training)
├── house_model.pkl     # Exported AI Model (Pickle)
├── USA_Housing.csv     # Training Dataset
└── requirements.txt    # Project Dependencies
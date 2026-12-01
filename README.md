<div align="center">
  <h1>💎 High-Value Product Purchase Predictor (Logistic Regression)</h1>
  <p>A supervised Machine Learning classification model built with <b>Scikit-Learn</b> using <b>Logistic Regression</b> to predict whether an e-commerce customer will purchase a high-value product based on their <b>Age</b>, <b>Time Spent on Website</b>, and <b>Cart Activity</b>.</p>

  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/Algorithm-Logistic_Regression-10B981?style=for-the-badge" />
</div>

---

## 🎯 Problem Statement

An e-commerce company wants to optimize its marketing strategies by predicting whether a customer will purchase a high-value product (`1 = Yes`, `0 = No`) based on three behavioral and demographic features:
- **Age**
- **Time Spent on the Website**
- **Added Item to Cart** (`0 = No`, `1 = Yes`)

---

## ⚙️ How It Works

1. **Data Preparation:** Stores customer records (`Age`, `Time Spent`, `Added to Cart`) and purchase outcomes in NumPy arrays.
2. **Train-Test Split:** Splits the dataset into 80% training and 20% testing sets (`random_state=42`).
3. **Model Training & Evaluation:** Trains a `LogisticRegression` classifier on the training set and evaluates accuracy using `model.score()`.
4. **Interactive Prediction:** Takes a customer's name, age, time spent on the website, and cart status via terminal input to predict whether they are likely to buy the high-value product.

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **Libraries:** `numpy`, `pandas`, `scikit-learn` (`LogisticRegression`, `train_test_split`)

---

## 🚀 Installation & Usage

```bash
git clone [https://github.com/KiafAhmadKhan/whether-a-customer-will-purchase-a-high-value-poduct-or-not.git](https://github.com/KiafAhmadKhan/whether-a-customer-will-purchase-a-high-value-poduct-or-not.git)
cd whether-a-customer-will-purchase-a-high-value-poduct-or-not
pip install numpy pandas scikit-learn
python main.py

(Replace main.py with your actual .py filename.)

Example Input
Plaintext
enter coustomer name: Aman
enter your age: 28
enter time spent: 35
added to cart 0 or 1('0 for no, 1 for yes'): 1
coustomer wants to buy the product

👨‍💻 Author
Kaif Ahmad Khan

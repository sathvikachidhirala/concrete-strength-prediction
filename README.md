# Concrete Strength Predictor

I'm a Civil Engineering student learning machine learning. This model predicts the compressive strength of a concrete mix (in MPa) based on its ingredients and curing age.

**Try the app:** https://concrete-strength-prediction-j7zptfmt4shhrphycpfizw.streamlit.app/

## The Short Version

- **Goal:** Predict concrete compressive strength without waiting for a laboratory test.
- **Data:** 1,005 concrete mixes from the UCI Concrete Compressive Strength dataset.
- **Best Model:** Gradient Boosting with additional features based on civil engineering concepts.
- **Result:** R² of **0.93**. On concrete mixes the model had never seen before, the average absolute prediction error was approximately **2.9 MPa**.
- **App:** Enter the concrete mix details and get the predicted compressive strength.

## Why I Chose This Project

In Concrete Technology, we learn that the strength of concrete depends on factors such as cement, water, admixtures, and curing age.

Normally, compressive strength is determined by casting concrete cubes and testing them in a compression testing machine. I wanted to explore whether a machine learning model could learn these relationships from existing data and predict concrete strength.

This project helped me connect my Civil Engineering knowledge with my CSE minor and apply machine learning to a real-world engineering problem.

## The Data

The dataset originally contained 1,030 records. I removed 25 duplicate rows, leaving 1,005 records for model development. There were no missing values.

**Input features:**

All ingredient quantities are measured in kg/m³, except curing age.

- Cement
- Blast Furnace Slag
- Fly Ash
- Water
- Superplasticizer
- Coarse Aggregate
- Fine Aggregate
- Curing Age (days)

**Target variable:** Concrete Compressive Strength (MPa).

## What I Did

1. **Exploratory Data Analysis:** Checked data distributions, correlations, and outliers. Plotting compressive strength against the water-cement ratio showed that strength generally decreases as the ratio increases, which agrees with Abrams' law.

2. **Built a Baseline Model:** Started with Linear Regression to establish a baseline for comparison.

3. **Trained Multiple Models:** Tried Random Forest and Gradient Boosting. Both performed much better than the baseline model.

4. **Compared Models Using 5-Fold Cross-Validation:** My initial attempt produced unusual scores because the dataset was stored in order and I had not shuffled it. After shuffling the data, the scores became more reasonable. This taught me the importance of shuffling data and checking the variation in cross-validation scores, not just their average.

5. **Feature Engineering:** Created additional features based on civil engineering concepts:
   - Water/Cement Ratio
   - Total Binder (Cement + Slag + Fly Ash)
   - Water/Binder Ratio
   - Logarithm of Curing Age

   These features improved the cross-validated R² from 0.923 to 0.936.

6. **Hyperparameter Tuning:** Used RandomizedSearchCV to tune the Gradient Boosting model, using only the training data.

7. **Final Model Evaluation:** Evaluated the tuned model on 20% of the data that was kept separate during training.

8. **Built a Streamlit App:** Developed an interactive application where users can enter concrete mix proportions and obtain predicted compressive strength.

## Results

### Model Comparison

The following results were obtained using 5-fold cross-validation with the original eight input features.

| Model | R² Score | MAE (MPa) |
|---|---:|---:|
| Linear Regression | 0.594 | 8.21 |
| Random Forest | 0.909 | 3.45 |
| Gradient Boosting | 0.923 | 3.18 |

### Final Model Performance

The tuned Gradient Boosting model with additional engineered features was evaluated on the 20% test dataset.

| Evaluation Metric | Value |
|---|---:|
| R² Score | 0.931 |
| Mean Absolute Error (MAE) | 2.89 MPa |
| Root Mean Squared Error (RMSE) | 4.53 MPa |

Adding civil engineering-based features improved the model noticeably (cross-validated R² from 0.923 to 0.936), while hyperparameter tuning made little further difference.

## What the Model Learned

In the Random Forest, curing age (0.36) and cement content (0.31) were the most important features, followed by water content (0.09).

This agrees with the concepts learned in Concrete Technology:

- Cement contributes to the strength development of concrete.
- Longer curing generally leads to higher compressive strength.
- Increasing the water-cement ratio generally reduces concrete strength.

It was interesting to see the model identify relationships that are also explained by civil engineering principles.

## Things to Keep in Mind

- The model was trained using laboratory concrete mix data, so its predictions may not accurately represent actual site conditions.
- It works best for concrete mixes similar to those in the training dataset.
- Predictions for unusual mixes, such as very high water content with very little cement, may be unreliable.
- Predictions may change in small steps rather than smoothly because Gradient Boosting is a tree-based model.
- The dataset contains similar concrete mixes tested at different curing ages, so the test performance may be somewhat optimistic.
- This is an educational machine learning project and should not be used for actual structural design or construction decisions.

## Run It Yourself

Make sure you have Python 3.12 or 3.13 installed.

Open a terminal in the project folder and run:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

On Mac or Linux, use the following command to activate the virtual environment:

```bash
source venv/bin/activate
```

**Note:** The project uses scikit-learn version 1.6.1, as the saved model was trained using this version. Use the same version to avoid model loading compatibility issues.

### Sample Input

Try this concrete mix in the app:

- Cement: 280 kg/m³
- Blast Furnace Slag: 0 kg/m³
- Fly Ash: 0 kg/m³
- Water: 180 kg/m³
- Superplasticizer: 6 kg/m³
- Coarse Aggregate: 970 kg/m³
- Fine Aggregate: 770 kg/m³
- Curing Age: 28 days

The model should predict approximately **26.5 MPa**.

## Files in This Project

- `Concrete_ML.ipynb` – Jupyter Notebook containing the complete data analysis, feature engineering, model training, and evaluation.
- `app.py` – Streamlit application.
- `concrete_model.pkl` – Saved trained machine learning model.
- `feature_columns.pkl` – Saved input feature columns.
- `requirements.txt` – List of required Python libraries.

## About Me

**Ch. Sathvika**  
B.Tech Civil Engineering with a CSE Minor  
National Institute of Technology, Warangal (NIT Warangal)

**GitHub:** [sathvikachidhirala](https://github.com/sathvikachidhirala)

**Tools and Technologies:** Python, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, Streamlit, and Google Colab.

## Dataset Reference

I-Cheng Yeh, "Modeling of strength of high-performance concrete using artificial neural networks", Cement and Concrete Research, 1998.

Dataset: [UCI Machine Learning Repository – Concrete Compressive Strength](https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength)

This project demonstrates the application of machine learning techniques to solve a practical problem in civil engineering.

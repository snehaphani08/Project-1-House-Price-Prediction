 # Housing Price Prediction Using Machine Learning

## Project Description

This project predicts house prices using Linear Regression. It loads and inspects a housing dataset, cleans its data, performs exploratory analysis and visualizations, trains and evaluates a model, and saves predictions and model files.

The model uses five numerical input features: `area`, `bedrooms`, `bathrooms`, `stories`, and `parking`. Other numerical and categorical columns are explored and visualized, but are not used as model inputs.

## Objectives

- Load and explore the housing dataset.
- Identify missing values and duplicate records.
- Clean and preprocess the dataset, including handling missing values.
- Explore numerical and categorical columns and create visualizations.
- Select the five numerical features used for prediction.
- Split the dataset into training and testing sets.
- Train a Linear Regression model.
- Evaluate performance using RMSE and R² score.
- Interpret model coefficients and visualize actual versus predicted prices.
- Save the trained model, feature order, cleaned dataset, and test predictions.
- Generate an example prediction for a house with specified feature values.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib

## Features Used

1. Area
2. Bedrooms
3. Bathrooms
4. Stories
5. Parking

**Target variable:** House price

## Project Workflow

1. Load `Housing.csv` and display a preview, dataset information, and summary statistics.
2. Report missing values and duplicate rows.
3. Strip whitespace from column names and text values, remove duplicate rows, and validate the required columns.
4. Convert the five input features and `price` to numeric values. Drop rows without a target price, fill missing numerical values with their median, and fill missing categorical values with their most frequent value (or `Unknown` if no mode exists).
5. Explore numerical and categorical columns, including unique-value counts and category frequencies.
6. Display numerical histograms, a price distribution, area-versus-price scatter plot, correlation heatmap, feature boxplots, and categorical count plots.
7. Select `area`, `bedrooms`, `bathrooms`, `stories`, and `parking` as inputs and `price` as the target.
8. Split the data into 80% training and 20% testing sets using `random_state=42`.
9. Train a Linear Regression model, predict test-set prices, and report RMSE and R².
10. Display model coefficients and the intercept, and plot actual versus predicted prices.
11. Save the model and its feature order, reload them, and predict a sample house price.
12. Write the cleaned dataset and test-set actual/predicted prices to CSV files.

## Model Evaluation

- **RMSE (Root Mean Squared Error):** Measures the typical prediction error in house-price units.
- **R² score:** Measures how much of the variation in house prices is explained by the model.

The script prints both values when executed. It also prints the model coefficients and intercept. Results depend on the input dataset.

## Generated Output Files

- `Cleaned_Housing.csv` — Cleaned housing dataset.
- `Housing_Predictions.csv` — Actual and predicted house prices.
- `housing_price_model.pkl` — Saved Linear Regression model.
- `housing_model_features.pkl` — Saved feature order used by the model.

The script also opens plots interactively during execution.

## How to Run the Project

1. Install Python and the required libraries:

	```bash
	py -m pip install pandas numpy matplotlib seaborn scikit-learn joblib
	```

2. Place `Housing.csv` in the same folder from which you run the Python script. It must contain `price`, `area`, `bedrooms`, `bathrooms`, `stories`, and `parking` columns.
3. Run the program:

	```bash
	python housing_price_prediction.py
	```

4. View the plots and printed evaluation results, then find the generated CSV and model files in the current working folder. The script waits for Enter before closing.

## Expected Outcome

The project demonstrates how Linear Regression can be applied to housing data to estimate house prices, evaluate prediction accuracy, and save a trained model for future use.

---

**Author:** Kammari Sneha Phani

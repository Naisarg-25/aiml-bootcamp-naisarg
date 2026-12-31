# Linear Model Pipeline — California Housing

## Project overview

This project builds and evaluates regression models to predict median house values using the California Housing dataset.

The goal is to compare a simple baseline with Linear Regression, Ridge, and Lasso, then build a complete Scikit-learn Pipeline using feature scaling and LassoCV.

## Models compared

- DummyRegressor — baseline model
- Linear Regression — ordinary linear regression
- Ridge — linear regression with L2 regularisation
- Lasso — linear regression with L1 regularisation
- Tuned LassoCV — Lasso with alpha selected using cross-validation
- Final Pipeline — StandardScaler followed by LassoCV

## Method

1. Load and explore the California Housing dataset.
2. Split the data into training and test sets (80/20).
3. Compare models using 5-fold cross-validation on the training data.
4. Tune the Lasso regularisation parameter using cross-validation.
5. Build a Scikit-learn Pipeline containing scaling and LassoCV.
6. Interpret and save the final model's coefficients.
7. Evaluate the chosen pipeline once on the held-out test set.

The test set is kept separate from model selection and tuning.

## Results

See `model_comparison.csv` for the model comparison table.

Final test R²: **[INSERT YOUR FINAL TEST R² HERE]**

The coefficient chart is saved as `coefficients.png`.

## Interpretation

The model coefficients show the direction and relative size of each feature's association with predicted house value, with the input features standardised before fitting.

A positive coefficient indicates a positive association, while a negative coefficient indicates a negative association, holding the other features constant.

Coefficients describe model relationships, not proof of causation.

## How to run

1. Install Python and Jupyter Notebook.
2. Install the required packages:

   ```bash
   pip install numpy pandas matplotlib scikit-learn jupyter
   ```

3. Open `linear_model_pipeline.ipynb`.
4. Run the notebook cells from top to bottom.

## Project files

- `linear_model_pipeline.ipynb` — complete workflow and analysis.
- `model_comparison.csv` — cross-validation and final test results.
- `coefficients.png` — final model coefficient chart.
- `README.md` — project documentation.
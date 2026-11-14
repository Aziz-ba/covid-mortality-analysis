import pandas as pd
import statsmodels.formula.api as smf


def run_multivariate_ols(
    df: pd.DataFrame,
    target_col: str = "mortality_rate",
    age_col: str = "age_median",
    smoking_col: str = "smoking_rate",
):
    """
    Fits a multivariate OLS regression model controlling for age_median and smoking_rate.

    Parameters
    ----------
    df : pd.DataFrame
        Data containing COVID-19 mortality and demographic features.
    target_col : str
        Column name for the dependent variable (mortality rate).
    age_col : str
        Column name for the median age variable.
    smoking_col : str
        Column name for the smoking rate variable.

    Returns
    -------
    statsmodels.regression.linear_model.RegressionResultsWrapper
        Fitted statsmodels OLS regression results.
    """
    data = df.dropna(subset=[target_col, age_col, smoking_col]).copy()
    formula = f"{target_col} ~ {age_col} + {smoking_col}"
    model = smf.ols(formula=formula, data=data).fit()
    return model

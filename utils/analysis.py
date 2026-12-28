
import pandas as pd
import numpy as np


def analyse_dataset(df):

    # Basic information
    total_rows = len(df)
    total_columns = len(df.columns)

    # Missing values
    missing_values = df.isnull().sum()

    # Duplicate records
    duplicate_rows = df.duplicated().sum()

    # Numeric columns
    numeric_columns = df.select_dtypes(
        include=np.number
    ).columns.tolist()

    # Text columns
    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    # Statistical summary
    if numeric_columns:
        statistics = df[numeric_columns].describe().round(2)
    else:
        statistics = pd.DataFrame()

    return {
        "total_rows": total_rows,
        "total_columns": total_columns,
        "missing_values": missing_values,
        "duplicate_rows": duplicate_rows,
        "numeric_columns": numeric_columns,
        "categorical_columns": categorical_columns,
        "statistics": statistics
    }

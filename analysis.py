
import pandas as pd


def analyze_dataset(file):

    # Read uploaded CSV file
    df = pd.read_csv(file)

    # Basic dataset information
    total_rows = len(df)
    total_columns = len(df.columns)

    # Missing values in each column
    missing_values = {
        column: int(count)
        for column, count in df.isnull().sum().items()
    }

    # Duplicate rows
    duplicate_rows = int(df.duplicated().sum())

    # Statistical summary
    summary = df.describe(include="all").fillna("").to_dict()

    return {
        "total_rows": total_rows,
        "total_columns": total_columns,
        "column_names": list(df.columns),
        "missing_values": missing_values,
        "duplicate_rows": duplicate_rows,
        "summary": summary
    }

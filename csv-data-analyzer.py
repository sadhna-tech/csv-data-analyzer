import pandas as pd

file_path = input("Enter CSV file path: ")

try:
    df = pd.read_csv(file_path)

    print("\n===== CSV INFORMATION =====")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\n===== COLUMN NAMES =====")
    print(list(df.columns))

    print("\n===== SUMMARY STATISTICS =====")
    print(df.describe())

    numeric_columns = df.select_dtypes(include="number")

    if not numeric_columns.empty:
        print("\n===== AVERAGES =====")
        print(numeric_columns.mean())

        print("\n===== MAXIMUM VALUES =====")
        print(numeric_columns.max())

        print("\n===== MINIMUM VALUES =====")
        print(numeric_columns.min())

except FileNotFoundError:
    print("CSV file not found.")

except Exception as e:
    print("Error:", e)
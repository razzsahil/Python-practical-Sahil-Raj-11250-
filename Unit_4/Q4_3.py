# Name: Sahil Raj
# Roll Number: 11250
# Unit: 4
# Question Number: 4.3

import numpy as np

def main():
    np.random.seed(42)
    daily_values = np.random.randint(100, 1000, size=120).astype(float)
    matrix = daily_values.reshape(30, 4)
    weekly_view = matrix.reshape(3, 10, 4)

    # Insert sample invalid values and replace them with column medians.
    matrix[2, 1] = np.nan
    matrix[17, 3] = np.nan
    column_medians = np.nanmedian(matrix, axis=0)
    invalid_rows, invalid_cols = np.where(np.isnan(matrix))
    for row, col in zip(invalid_rows, invalid_cols):
        matrix[row, col] = column_medians[col]

    print("Daily matrix shape:", matrix.shape)
    print("Weekly view shape:", weekly_view.shape)
    print("\nRow-wise totals (first 5 days):", np.sum(matrix, axis=1)[:5])
    print("Row-wise means (first 5 days):", np.round(np.mean(matrix, axis=1)[:5], 2))
    print("Column-wise totals:", np.sum(matrix, axis=0))
    print("Column-wise means:", np.round(np.mean(matrix, axis=0), 2))
    print("Column-wise standard deviations:", np.round(np.std(matrix, axis=0), 2))
    print("Highest-value store index per day (first 5):", np.argmax(matrix, axis=1)[:5])

    print("\nWeek 1, Store 1 values:", weekly_view[0, :, 0])
    print("First 7 days, Store 2:", matrix[:7, 1])

    threshold = np.percentile(matrix, 90)
    outliers = matrix[matrix > threshold]
    print(f"\n90th percentile threshold: {threshold:.2f}")
    print("Outliers above 90th percentile:", outliers)

    # Broadcasting: convert each store's daily values into percentage share.
    row_totals = matrix.sum(axis=1, keepdims=True)
    percentage_share = matrix / row_totals * 100
    tax_inclusive = matrix * (1 + np.array([0.05, 0.08, 0.10, 0.12]))
    print("\nPercentage share for first day:", np.round(percentage_share[0], 2))
    print("Tax-inclusive values for first day:", np.round(tax_inclusive[0], 2))
    print("Invalid values replaced using column medians:", len(invalid_rows))

if __name__ == "__main__":
    main()

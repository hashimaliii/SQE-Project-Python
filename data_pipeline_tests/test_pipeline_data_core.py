import pytest
import pandas as pd
import numpy as np
from numpy import nan
import time

@pytest.fixture
def df():
    df = pd.read_excel('source/Product.xlsx')
    return df

# check if column exists
def test_col_exists(df):
    name="ProductKey"
    assert name in df.columns

# check for nulls
def test_null_check(df):
    assert df['ProductKey'].notnull().all()

# check values are unique
def test_unique_check(df):
    assert pd.Series(df['ProductKey']).is_unique

# check data type
def test_productkey_dtype_int(df):
    assert (df['ProductKey'].dtype == int or df['ProductKey'].dtype == np.int64)

# check data type
def test_productname_dtype_srt(df):
    assert (df['EnglishProductName'].dtype == str or  df['EnglishProductName'].dtype == 'O')

# check values in range
def test_range_val(df):
    assert df['SafetyStockLevel'].between(0,1000).any()

# check values in a list
def test_range_val_str(df):
    assert set(df.Color.unique()) == {nan, 'Black', 'Silver', 'Red', 'White', 'Blue', 'Multi', 'Yellow','Grey', 'Silver/Black'}

# End-to-End Test: Validate data pipeline from input to output
# def test_end_to_end_pipeline(df):
#     # Simulate a data transformation
#     df['DiscountedPrice'] = df['ListPrice'] * 0.9  # Example transformation

#     # Assert transformations
#     assert 'DiscountedPrice' in df.columns
#     assert (df['DiscountedPrice'] == df['ListPrice'] * 0.9).all()


# Performance Test: Check processing time for large datasets
def test_pipeline_performance(df):
    large_df = pd.concat([df] * 1000, ignore_index=True)  # Simulate large dataset
    start_time = time.time()

    # Simulate a processing step
    large_df['Processed'] = large_df['ListPrice'] * 1.1

    end_time = time.time()
    elapsed_time = end_time - start_time

    # Assert performance threshold (example: 2 seconds)
    assert elapsed_time < 2, f"Processing took too long: {elapsed_time} seconds"


# Data Consistency Test: Validate transformations
# def test_transformation_consistency(df):
#     # Simulate adding a new column based on existing data
#     df['PriceCategory'] = pd.cut(df['ListPrice'], bins=[0, 50, 100, 500, 1000],
#                                  labels=['Low', 'Medium', 'High', 'Very High'])

#     # Assert that all rows have a valid category
#     assert df['PriceCategory'].notnull().all()
#     assert set(df['PriceCategory'].unique()) <= {'Low', 'Medium', 'High', 'Very High'}


# Output Validation: Validate saved output file
def test_output_file(df, tmp_path):
    # Simulate pipeline output
    output_path = tmp_path / "output.xlsx"
    df.to_excel(output_path, index=False)

    # Reload and validate
    output_df = pd.read_excel(output_path)
    assert df.equals(output_df), "Output file content does not match original data"


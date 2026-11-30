
import pandas as pd
import pytest

from engine.cleaner import (
    handle_missing_values,
    remove_duplicate_records,
    standardize_text_columns,
    standardize_categories,
    clean_dataset,
    generate_cleaning_summary
)


# ==========================================
# TEST 1: MISSING VALUE HANDLING
# ==========================================

def test_handle_missing_values():

    df = pd.DataFrame({
        "Name": ["Rahul", "Priya", "Amit"],
        "Salary": [35000, None, 30000]
    })

    cleaned_df, audit_log = handle_missing_values(
        df,
        {"Salary": 32500}
    )

    assert cleaned_df["Salary"].isna().sum() == 0

    assert cleaned_df.loc[1, "Salary"] == 32500

    assert df["Salary"].isna().sum() == 1

    assert len(audit_log) == 1


# ==========================================
# TEST 2: DUPLICATE REMOVAL
# ==========================================

def test_remove_duplicate_records():

    df = pd.DataFrame({
        "Name": ["Rahul", "Priya", "Rahul"],
        "Age": [22, 24, 22]
    })

    cleaned_df, audit_log = remove_duplicate_records(df)

    assert len(cleaned_df) == 2

    assert cleaned_df.duplicated().sum() == 0

    assert len(audit_log) == 1

    assert len(df) == 3


# ==========================================
# TEST 3: WHITESPACE REMOVAL
# ==========================================

def test_standardize_text_columns():

    df = pd.DataFrame({
        "Department": [" IT ", "HR ", " Finance"]
    })

    cleaned_df, audit_log = standardize_text_columns(
        df,
        ["Department"]
    )

    assert cleaned_df["Department"].tolist() == [
        "IT", "HR", "Finance"
    ]

    assert df.loc[0, "Department"] == " IT "

    assert len(audit_log) == 1


# ==========================================
# TEST 4: CATEGORY STANDARDIZATION
# ==========================================

def test_standardize_categories():

    df = pd.DataFrame({
        "Department": [
            "Information Technology",
            "Human Resources",
            "IT"
        ]
    })

    replacements = {
        "Department": {
            "Information Technology": "IT",
            "Human Resources": "HR"
        }
    }

    cleaned_df, audit_log = standardize_categories(
        df,
        replacements
    )

    assert cleaned_df["Department"].tolist() == [
        "IT", "HR", "IT"
    ]

    assert len(audit_log) == 1


# ==========================================
# TEST 5: ORIGINAL DATASET PRESERVATION
# ==========================================

def test_original_dataset_is_preserved():

    df = pd.DataFrame({
        "Name": ["Rahul", "Priya", "Rahul"],
        "Salary": [35000, None, 35000]
    })

    original_df = df.copy(deep=True)

    cleaned_df, audit_log = clean_dataset(
        df,
        fill_values={"Salary": 30000},
        remove_duplicates=True
    )

    pd.testing.assert_frame_equal(df, original_df)

    assert len(cleaned_df) == 2


# ==========================================
# TEST 6: INVALID COLUMN HANDLING
# ==========================================

def test_invalid_column_raises_error():

    df = pd.DataFrame({
        "Name": ["Rahul", "Priya"]
    })

    with pytest.raises(ValueError):

        handle_missing_values(
            df,
            {"Salary": 30000}
        )


# ==========================================
# TEST 7: COMPLETE CLEANING PIPELINE
# ==========================================

def test_complete_cleaning_pipeline():

    df = pd.DataFrame({
        "Name": ["Rahul", "Priya", "Rahul"],
        "Department": [" IT ", "HR ", " IT "],
        "Salary": [35000, None, 35000]
    })

    cleaned_df, audit_log = clean_dataset(
        df,
        fill_values={"Salary": 30000},
        remove_duplicates=True,
        strip_columns=["Department"]
    )

    assert len(cleaned_df) == 2

    assert cleaned_df["Salary"].isna().sum() == 0

    assert cleaned_df["Department"].tolist() == [
        "IT", "HR"
    ]

    assert len(audit_log) == 3


# ==========================================
# TEST 8: CLEANING SUMMARY
# ==========================================

def test_generate_cleaning_summary():

    original_df = pd.DataFrame({
        "Name": ["Rahul", "Rahul", "Priya"],
        "Salary": [35000, 35000, None]
    })

    cleaned_df, audit_log = clean_dataset(
        original_df,
        fill_values={"Salary": 30000},
        remove_duplicates=True
    )

    summary = generate_cleaning_summary(
        original_df,
        cleaned_df,
        audit_log
    )

    assert summary["original_rows"] == 3

    assert summary["cleaned_rows"] == 2

    assert summary["original_missing_values"] == 1

    assert summary["remaining_missing_values"] == 0

    assert summary["original_duplicates"] == 1

    assert summary["remaining_duplicates"] == 0

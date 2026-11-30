
import pandas as pd


# ==========================================
# DATAGUARD AI - AUTOMATED DATA CLEANING
# ==========================================


# 1. VALIDATE COLUMN NAMES

def validate_columns(df, columns):

    if not columns:
        return

    missing_columns = [
        column for column in columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Columns not found in dataset: {missing_columns}"
        )


# 2. HANDLE MISSING VALUES

def handle_missing_values(df, fill_values):

    cleaned_df = df.copy()
    audit_log = []

    if not fill_values:
        return cleaned_df, audit_log

    validate_columns(cleaned_df, list(fill_values.keys()))

    for column, fill_value in fill_values.items():

        missing_before = int(
            cleaned_df[column].isna().sum()
        )

        if missing_before == 0:
            continue

        cleaned_df[column] = cleaned_df[column].fillna(
            fill_value
        )

        missing_after = int(
            cleaned_df[column].isna().sum()
        )

        audit_log.append({
            "operation": "MISSING_VALUE_HANDLING",
            "column": column,
            "records_affected": missing_before - missing_after,
            "method": "fillna",
            "replacement": str(fill_value),
            "description": (
                f"Filled {missing_before - missing_after} "
                f"missing values in {column}."
            )
        })

    return cleaned_df, audit_log


# 3. REMOVE DUPLICATE RECORDS

def remove_duplicate_records(df):

    cleaned_df = df.copy()

    duplicate_count = int(
        cleaned_df.duplicated().sum()
    )

    cleaned_df = cleaned_df.drop_duplicates(
        keep="first"
    ).reset_index(drop=True)

    audit_log = []

    if duplicate_count > 0:

        audit_log.append({
            "operation": "DUPLICATE_REMOVAL",
            "column": "All Columns",
            "records_affected": duplicate_count,
            "method": "drop_duplicates",
            "description": (
                f"Removed {duplicate_count} duplicate records. "
                "The first occurrence was preserved."
            )
        })

    return cleaned_df, audit_log


# 4. REMOVE EXTRA WHITESPACE FROM TEXT COLUMNS

def standardize_text_columns(df, columns):

    cleaned_df = df.copy()
    audit_log = []

    if not columns:
        return cleaned_df, audit_log

    validate_columns(cleaned_df, columns)

    for column in columns:

        if not (
            pd.api.types.is_object_dtype(cleaned_df[column])
            or pd.api.types.is_string_dtype(cleaned_df[column])
        ):
            raise ValueError(
                f"Column '{column}' is not a text column."
            )

        original_values = cleaned_df[column].copy()

        cleaned_df[column] = cleaned_df[column].apply(
            lambda value: (
                value.strip()
                if isinstance(value, str)
                else value
            )
        )

        changed_count = int(
            (
                original_values.notna()
                & cleaned_df[column].ne(original_values)
            ).sum()
        )

        if changed_count > 0:

            audit_log.append({
                "operation": "TEXT_STANDARDIZATION",
                "column": column,
                "records_affected": changed_count,
                "method": "strip",
                "description": (
                    f"Removed leading and trailing whitespace "
                    f"from {changed_count} values in {column}."
                )
            })

    return cleaned_df, audit_log


# 5. REPLACE INCONSISTENT CATEGORY VALUES

def standardize_categories(df, replacements):

    cleaned_df = df.copy()
    audit_log = []

    if not replacements:
        return cleaned_df, audit_log

    validate_columns(cleaned_df, list(replacements.keys()))

    for column, mapping in replacements.items():

        original_values = cleaned_df[column].copy()

        cleaned_df[column] = cleaned_df[column].replace(
            mapping
        )

        changed_count = int(
            (
                original_values.notna()
                & cleaned_df[column].ne(original_values)
            ).sum()
        )

        if changed_count > 0:

            audit_log.append({
                "operation": "CATEGORY_STANDARDIZATION",
                "column": column,
                "records_affected": changed_count,
                "method": "replace",
                "description": (
                    f"Standardized {changed_count} category "
                    f"values in {column}."
                )
            })

    return cleaned_df, audit_log


# 6. COMPLETE CLEANING PIPELINE

def clean_dataset(
    df,
    fill_values=None,
    remove_duplicates=False,
    strip_columns=None,
    replacements=None
):

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    # Always preserve the original dataset
    cleaned_df = df.copy(deep=True)

    complete_audit_log = []

    # Step A: Handle missing values
    cleaned_df, log = handle_missing_values(
        cleaned_df,
        fill_values or {}
    )

    complete_audit_log.extend(log)

    # Step B: Standardize text
    cleaned_df, log = standardize_text_columns(
        cleaned_df,
        strip_columns or []
    )

    complete_audit_log.extend(log)

    # Step C: Standardize categories
    cleaned_df, log = standardize_categories(
        cleaned_df,
        replacements or {}
    )

    complete_audit_log.extend(log)

    # Step D: Remove duplicate records
    if remove_duplicates:

        cleaned_df, log = remove_duplicate_records(
            cleaned_df
        )

        complete_audit_log.extend(log)

    return cleaned_df, complete_audit_log


# 7. GENERATE CLEANING SUMMARY

def generate_cleaning_summary(
    original_df,
    cleaned_df,
    audit_log
):

    total_changes = sum(
        item["records_affected"]
        for item in audit_log
    )

    return {
        "original_rows": len(original_df),
        "cleaned_rows": len(cleaned_df),
        "original_columns": len(original_df.columns),
        "cleaned_columns": len(cleaned_df.columns),
        "original_missing_values": int(
            original_df.isna().sum().sum()
        ),
        "remaining_missing_values": int(
            cleaned_df.isna().sum().sum()
        ),
        "original_duplicates": int(
            original_df.duplicated().sum()
        ),
        "remaining_duplicates": int(
            cleaned_df.duplicated().sum()
        ),
        "total_logged_changes": total_changes,
        "operations_performed": len(audit_log)
    }

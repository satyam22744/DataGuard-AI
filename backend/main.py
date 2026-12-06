
import pandas as pd
from pathlib import Path
from engine.analytics import generate_quality_comparison
from engine.profiler import profile_dataset
from engine.visualizer import (
    plot_quality_score_comparison,
    plot_dimension_comparison,
    plot_issue_resolution,
    plot_cleaning_effectiveness
)
from engine.quality_checker import run_quality_checks
from engine.scoring import generate_scoring_report
from engine.cleaner import (
    clean_dataset,
    generate_cleaning_summary
)


# ==========================================
# FUNCTION 1: QUALITY DETECTION REPORT
# ==========================================

def print_quality_report(issues):

    print("\n")
    print("=" * 60)
    print("       DATAGUARD AI - QUALITY DETECTION REPORT")
    print("=" * 60)

    if not issues:
        print("\nNo quality issues detected.")
        return

    print("\nTotal Issues Detected:", len(issues))

    severity_levels = ["Critical", "High", "Medium", "Low"]

    print("\nSEVERITY SUMMARY")

    for severity in severity_levels:

        count = sum(
            1 for issue in issues
            if issue["severity"] == severity
        )

        print(f"{severity}: {count}")

    print("\nDETAILED ISSUE REPORT")

    for number, issue in enumerate(issues, start=1):

        print("\n" + "-" * 60)

        print(f"Issue #{number}")
        print("Rule:", issue["rule"])
        print("Category:", issue["category"])
        print("Severity:", issue["severity"])
        print("Column:", issue["column"])
        print("Affected Records:", issue["count"])
        print("Row Indexes:", issue["rows"])
        print("Description:", issue["description"])
        print("Recommendation:", issue["recommendation"])

    print("\n" + "=" * 60)
    print("QUALITY DETECTION COMPLETED")
    print("=" * 60)


# ==========================================
# FUNCTION 2: ADVANCED SCORING REPORT
# ==========================================

def print_scoring_report(scoring_report):

    dimension_scores = scoring_report["dimension_scores"]
    overall_score = scoring_report["overall_score"]
    quality_rating = scoring_report["quality_rating"]
    dimension_weights = scoring_report["dimension_weights"]

    print("\n")
    print("=" * 60)
    print("       DATAGUARD AI - ADVANCED QUALITY SCORE")
    print("=" * 60)

    print("\nDIMENSION SCORES")

    for dimension, score in dimension_scores.items():

        weight = dimension_weights[dimension] * 100

        print(
            f"{dimension}: {score}/100 "
            f"(Weight: {weight:.0f}%)"
        )

    print("\nOverall Quality Score:", overall_score, "/100")
    print("Quality Rating:", quality_rating)

    # Issue impact explanations
    print("\nISSUE IMPACT EXPLANATIONS")

    explanations = scoring_report["issue_explanations"]

    if not explanations:
        print("No quality issues detected.")

    else:

        for number, explanation in enumerate(explanations, start=1):

            print("\n" + "-" * 55)
            print("Issue:", number)
            print("Rule:", explanation["rule"])
            print("Category:", explanation["category"])
            print("Column:", explanation["column"])
            print("Severity:", explanation["severity"])

            print(
                "Affected Records:",
                explanation["affected_records"]
            )

            print(
                "Affected Percentage:",
                explanation["affected_percentage"],
                "%"
            )

            print("Explanation:", explanation["explanation"])

            print(
                "Recommendation:",
                explanation["recommendation"]
            )

    # Column-level impact
    print("\nCOLUMN-LEVEL IMPACT")

    column_impact = scoring_report["column_impact"]

    if not column_impact:
        print("No column-level issues found.")

    else:

        for column, details in column_impact.items():

            print("\nColumn:", column)
            print("Issue Count:", details["issue_count"])
            print("Affected Records:", details["affected_records"])

            print(
                "Affected Percentage:",
                details["affected_percentage"],
                "%"
            )

    # Actionable recommendations
    print("\nACTIONABLE RECOMMENDATIONS")

    recommendations = scoring_report["recommendations"]

    if not recommendations:
        print("No recommendations required.")

    else:

        for number, recommendation in enumerate(
            recommendations, start=1
        ):

            print(
                f"{number}.",
                recommendation["recommendation"]
            )

    print("\n" + "=" * 60)
    print("ADAPTIVE QUALITY SCORING COMPLETED")
    print("=" * 60)


# ==========================================
# FUNCTION 3: CLEANING REPORT
# ==========================================

def print_cleaning_report(
    original_df,
    cleaned_df,
    audit_log
):

    summary = generate_cleaning_summary(
        original_df,
        cleaned_df,
        audit_log
    )

    print("\n")
    print("=" * 60)
    print("       DATAGUARD AI - CLEANING REPORT")
    print("=" * 60)

    print("\nBEFORE AND AFTER COMPARISON")

    print("Original Records:", summary["original_rows"])
    print("Cleaned Records:", summary["cleaned_rows"])

    print(
        "Original Missing Values:",
        summary["original_missing_values"]
    )

    print(
        "Remaining Missing Values:",
        summary["remaining_missing_values"]
    )

    print(
        "Original Duplicates:",
        summary["original_duplicates"]
    )

    print(
        "Remaining Duplicates:",
        summary["remaining_duplicates"]
    )

    print(
        "\nTotal Logged Changes:",
        summary["total_logged_changes"]
    )

    print("\nCLEANING AUDIT LOG")

    if not audit_log:
        print("No changes were required.")

    else:

        for number, item in enumerate(audit_log, start=1):

            print("\nOperation:", number)
            print("Type:", item["operation"])
            print("Column:", item["column"])

            print(
                "Affected Records:",
                item["records_affected"]
            )

            print("Description:", item["description"])

    print("\n" + "=" * 60)
    print("CLEANING REPORT COMPLETED")
    print("=" * 60)
    return summary


# ==========================================
# FUNCTION: QUALITY ANALYTICS REPORT
# ==========================================

def print_quality_comparison(analytics):

    print("\n")
    print("=" * 60)
    print("       DATAGUARD AI - QUALITY ANALYTICS")
    print("=" * 60)

    # Overall issue comparison
    print("\nISSUE COMPARISON")

    print(
        "Original Findings:",
        analytics["original_issue_count"]
    )

    print(
        "Remaining Findings:",
        analytics["cleaned_issue_count"]
    )

    print(
        "Issue Reduction:",
        analytics["issue_reduction_percentage"],
        "%"
    )

    # Overall score comparison
    print("\nQUALITY SCORE COMPARISON")

    print(
        "Original Score:",
        analytics["original_score"]
    )

    print(
        "Cleaned Score:",
        analytics["cleaned_score"]
    )

    print(
        "Score Difference:",
        analytics["score_difference"]
    )

    # Dimension-wise comparison
    print("\nDIMENSION-WISE COMPARISON")

    for dimension, details in analytics["dimension_comparison"].items():

        print(f"\n{dimension}")
        print("Before:", details["before"])
        print("After:", details["after"])
        print("Change:", details["change"])

    # Resolved issue types
    print("\nRESOLVED ISSUE TYPES")

    if not analytics["resolved_issues"]:
        print("No issue types were resolved.")

    else:

        for issue in analytics["resolved_issues"]:

            print(
                f'{issue["rule"]} in {issue["column"]}: '
                f'{issue["count"]} resolved'
            )

    # Newly detected issue types
    print("\nNEWLY DETECTED ISSUE TYPES")

    if not analytics["new_issues"]:
        print("No new issue types detected.")

    else:

        for issue in analytics["new_issues"]:

            print(
                f'{issue["rule"]} in {issue["column"]}: '
                f'{issue["count"]} newly detected'
            )

    print("\n" + "=" * 60)
    print("QUALITY ANALYTICS COMPLETED")
    print("=" * 60)

# ==========================================
# FUNCTION 4: SAVE CLEANED DATASET
# ==========================================

def save_cleaned_dataset(cleaned_df, original_file_name):

    base_dir = Path(__file__).resolve().parent

    reports_dir = base_dir / "reports"

    # Create reports folder if it doesn't exist
    reports_dir.mkdir(parents=True, exist_ok=True)

    # Generate a separate cleaned filename
    output_file = (
        reports_dir /
        f"{Path(original_file_name).stem}_cleaned.csv"
    )

    # Save cleaned DataFrame without Pandas index
    cleaned_df.to_csv(output_file, index=False)

    print("\nCLEANED DATASET EXPORTED")
    print("Saved Location:", output_file)

    return output_file


# ==========================================
# FUNCTION 5: AUTOMATED DATA CLEANING
# ==========================================

def run_cleaning_workflow(df):

    print("\n")
    print("=" * 60)
    print("       DATAGUARD AI - AUTOMATED CLEANING")
    print("=" * 60)

    # Prepare missing-value replacements
    fill_values = {}

    if "Salary" in df.columns:

        if df["Salary"].isna().any():

            salary_median = df["Salary"].median()

            if not pd.isna(salary_median):

                fill_values["Salary"] = salary_median

                print(
                    "\nProposed action: Fill missing Salary values "
                    "with median:",
                    salary_median
                )

    # Check for duplicate records
    remove_duplicates = df.duplicated().any()

    if remove_duplicates:
        print("Proposed action: Remove duplicate records.")

    # Identify text columns
    strip_columns = list(
        df.select_dtypes(
            include=["object", "string"]
        ).columns
    )

    print(
        "Proposed action: Remove extra whitespace from:",
        strip_columns
    )

    print("\nOriginal dataset will not be modified.")

    approval = input(
        "\nDo you approve these cleaning operations? (yes/no): "
    ).strip().lower()

    if approval != "yes":

        print("\nCleaning cancelled by user.")
        print("Original dataset remains unchanged.")

        return None, None

    # Execute approved cleaning operations
    cleaned_df, audit_log = clean_dataset(
        df,
        fill_values=fill_values,
        remove_duplicates=remove_duplicates,
        strip_columns=strip_columns
    )

    # Print cleaning report
    cleaning_summary = print_cleaning_report(
    df,
    cleaned_df,
    audit_log
    )
    # Export cleaned dataset
    save_cleaned_dataset(
        cleaned_df,
        "sample.csv"
    )

    print("\nOriginal dataset remains unchanged.")

    return cleaned_df,cleaning_summary


# ==========================================
# FUNCTION 6: MAIN APPLICATION
# ==========================================

def main():

    print("\n")
    print("=" * 60)
    print("                  DATAGUARD AI")
    print("       DATA QUALITY INTELLIGENCE PLATFORM")
    print("=" * 60)

    # Find backend directory
    base_dir = Path(__file__).resolve().parent

    # Locate sample dataset
    file_path = base_dir / "data" / "sample.csv"

    # --------------------------------------
    # STEP 1: DATASET PROFILING
    # --------------------------------------

    print("\nSTEP 1: DATASET PROFILING")

    df = profile_dataset(file_path)

    if df is None:

        print("\nApplication stopped: Dataset could not be loaded.")

        return

    # --------------------------------------
    # STEP 2: QUALITY ISSUE DETECTION
    # --------------------------------------

    print("\nSTEP 2: DATA QUALITY DETECTION")

    issues = run_quality_checks(df)

    print_quality_report(issues)

    # --------------------------------------
    # STEP 3: ADVANCED QUALITY SCORING
    # --------------------------------------

    print("\nSTEP 3: ADVANCED QUALITY SCORING")

    scoring_report = generate_scoring_report(
        issues,
        len(df)
    )

    print_scoring_report(scoring_report)

    # --------------------------------------
    # STEP 4: AUTOMATED DATA CLEANING
    # --------------------------------------

    print("\nSTEP 4: AUTOMATED DATA CLEANING")

    cleaned_df, cleaning_summary = run_cleaning_workflow(df)

    
    # --------------------------------------
    # STEP 5: QUALITY ANALYTICS
    # --------------------------------------

    if cleaned_df is not None:

        print("\nSTEP 5: QUALITY ANALYTICS")

        # Re-evaluate cleaned dataset
        cleaned_issues = run_quality_checks(cleaned_df)

        cleaned_scoring_report = generate_scoring_report(
            cleaned_issues,
            len(cleaned_df)
        )

        # Generate comparison analytics
        analytics = generate_quality_comparison(
            original_issues=issues,
            cleaned_issues=cleaned_issues,
            original_report=scoring_report,
            cleaned_report=cleaned_scoring_report
        )

        # Display analytics report
        print_quality_comparison(analytics)
        # Generate quality score chart
        reports_dir = base_dir / "reports"

        plot_quality_score_comparison(
            analytics,
            reports_dir
        )
        plot_dimension_comparison(
            analytics,
            reports_dir
        )
        plot_issue_resolution(
            analytics,
            reports_dir
        )
        plot_cleaning_effectiveness(
            cleaning_summary,
            reports_dir
        )

    else:

        print("\nSTEP 5: QUALITY ANALYTICS SKIPPED")
        print("Cleaning was not performed.")


    # --------------------------------------
    # STEP 6: APPLICATION SUMMARY
    # --------------------------------------

    print("\n")
    print("=" * 60)
    print("              DATAGUARD AI SUMMARY")
    print("=" * 60)

    print("Dataset:", file_path.name)
    print("Total Records:", len(df))
    print("Total Columns:", len(df.columns))
    print("Original Quality Issues:", len(issues))

    print(
        "Original Quality Score:",
        scoring_report["overall_score"],
        "/100"
    )

    print(
        "Original Quality Rating:",
        scoring_report["quality_rating"]
    )

    if cleaned_df is not None:

        print("Cleaning Status: Completed")

        print(
            "Cleaned Quality Score:",
            cleaned_scoring_report["overall_score"],
            "/100"
        )

    else:

        print("Cleaning Status: Not performed")

    print("\nDATAGUARD AI EXECUTION COMPLETED")

    print("=" * 60)


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":

    main()

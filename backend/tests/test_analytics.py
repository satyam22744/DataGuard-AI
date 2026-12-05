
from engine.analytics import generate_quality_comparison


def create_issue(rule, column):
    return {
        "rule": rule,
        "column": column
    }


def create_report(overall_score, dimensions):
    return {
        "overall_score": overall_score,
        "dimension_scores": dimensions
    }


def test_issue_reduction_percentage():

    original_issues = [
        create_issue("MISSING_VALUES", "Email"),
        create_issue("MISSING_VALUES", "Salary"),
        create_issue("DUPLICATE_RECORDS", "All Columns"),
        create_issue("OUT_OF_RANGE", "Age"),
        create_issue("STATISTICAL_OUTLIER", "Age")
    ]

    cleaned_issues = [
        create_issue("MISSING_VALUES", "Email"),
        create_issue("OUT_OF_RANGE", "Age"),
        create_issue("STATISTICAL_OUTLIER", "Age")
    ]

    original_report = create_report(89.5, {})
    cleaned_report = create_report(89.5, {})

    result = generate_quality_comparison(
        original_issues,
        cleaned_issues,
        original_report,
        cleaned_report
    )

    assert result["issue_reduction_percentage"] == 40.0
    assert result["original_issue_count"] == 5
    assert result["cleaned_issue_count"] == 3


def test_resolved_issue_types():

    original_issues = [
        create_issue("MISSING_VALUES", "Salary"),
        create_issue("DUPLICATE_RECORDS", "All Columns")
    ]

    cleaned_issues = []

    report = create_report(90, {})

    result = generate_quality_comparison(
        original_issues,
        cleaned_issues,
        report,
        report
    )

    assert len(result["resolved_issues"]) == 2
    assert result["new_issues"] == []


def test_dimension_score_comparison():

    original_issues = []
    cleaned_issues = []

    original_dimensions = {
        "Completeness": 85.0,
        "Validity": 88.0,
        "Uniqueness": 94.0,
        "Consistency": 94.0
    }

    cleaned_dimensions = {
        "Completeness": 85.0,
        "Validity": 85.0,
        "Uniqueness": 100.0,
        "Consistency": 92.5
    }

    original_report = create_report(
        89.5,
        original_dimensions
    )

    cleaned_report = create_report(
        89.5,
        cleaned_dimensions
    )

    result = generate_quality_comparison(
        original_issues,
        cleaned_issues,
        original_report,
        cleaned_report
    )

    assert result["dimension_comparison"]["Uniqueness"]["change"] == 6.0

    assert result["dimension_comparison"]["Validity"]["change"] == -3.0

    assert result["dimension_comparison"]["Consistency"]["change"] == -1.5


def test_no_original_issues():

    report = create_report(100, {
        "Completeness": 100
    })

    result = generate_quality_comparison(
        [],
        [],
        report,
        report
    )

    assert result["issue_reduction_percentage"] == 0.0
    assert result["original_issue_count"] == 0
    assert result["cleaned_issue_count"] == 0


from collections import Counter


def get_issue_key(issue):
    """
    Create a unique identifier for an issue type.

    We use the rule and column so that an issue
    can still be matched if its row index changes
    after duplicate removal.
    """

    return (
        issue["rule"],
        issue["column"]
    )


def generate_quality_comparison(
    original_issues,
    cleaned_issues,
    original_report,
    cleaned_report
):
    """
    Compare the original and cleaned dataset.

    Returns issue statistics, score changes,
    dimension comparisons, and resolved issue types.
    """

    # Count issue types in both datasets
    original_counts = Counter(
        get_issue_key(issue)
        for issue in original_issues
    )

    cleaned_counts = Counter(
        get_issue_key(issue)
        for issue in cleaned_issues
    )

    # Find issue types that were resolved
    resolved_counts = original_counts - cleaned_counts

    # Find newly detected issue types
    new_counts = cleaned_counts - original_counts

    # Calculate issue reduction percentage
    original_issue_count = len(original_issues)
    cleaned_issue_count = len(cleaned_issues)

    if original_issue_count > 0:

        issue_reduction = round(
            (
                original_issue_count - cleaned_issue_count
            ) / original_issue_count * 100,
            2
        )

    else:
        issue_reduction = 0.0

    # Compare overall scores
    original_score = original_report["overall_score"]
    cleaned_score = cleaned_report["overall_score"]

    score_difference = round(
        cleaned_score - original_score,
        2
    )

    # Compare individual quality dimensions
    original_dimensions = original_report["dimension_scores"]
    cleaned_dimensions = cleaned_report["dimension_scores"]

    dimension_comparison = {}

    for dimension in original_dimensions:

        before = original_dimensions[dimension]
        after = cleaned_dimensions[dimension]

        dimension_comparison[dimension] = {
            "before": before,
            "after": after,
            "change": round(after - before, 2)
        }

    # Prepare resolved issue details
    resolved_issues = []

    for (rule, column), count in resolved_counts.items():

        resolved_issues.append({
            "rule": rule,
            "column": column,
            "count": count
        })

    # Prepare newly detected issue details
    new_issues = []

    for (rule, column), count in new_counts.items():

        new_issues.append({
            "rule": rule,
            "column": column,
            "count": count
        })

    return {
        "original_issue_count": original_issue_count,
        "cleaned_issue_count": cleaned_issue_count,
        "issue_reduction_percentage": issue_reduction,
        "original_score": original_score,
        "cleaned_score": cleaned_score,
        "score_difference": score_difference,
        "dimension_comparison": dimension_comparison,
        "resolved_issues": resolved_issues,
        "new_issues": new_issues,
        "remaining_issues": cleaned_issues
    }

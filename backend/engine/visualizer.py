# visualization hoga isme sare reports ka...
from pathlib import Path
import matplotlib.pyplot as plt


def plot_quality_score_comparison(analytics, output_dir):

    # Extract scores from analytics dictionary
    original_score = analytics["original_score"]
    cleaned_score = analytics["cleaned_score"]

    # Prepare chart data
    labels = ["Original Dataset", "Cleaned Dataset"]

    scores = [
        original_score,
        cleaned_score
    ]

    # Create the chart
    plt.figure(figsize=(8, 5))

    bars = plt.bar(
        labels,
        scores,
        width=0.5
    )

    # Add score labels above each bar
    for bar in bars:

        height = bar.get_height()

        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height + 1,
            f"{height:.1f}",
            ha="center",
            fontsize=11
        )

    # Chart formatting
    plt.title(
        "DataGuard AI - Quality Score Comparison",
        fontsize=14
    )

    plt.xlabel("Dataset")
    plt.ylabel("Quality Score")

    plt.ylim(0, 110)

    plt.grid(
        axis="y",
        linestyle="--",
        alpha=0.4
    )

    plt.tight_layout()

    # Create output directory
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Save chart
    output_file = output_dir / "quality_score_comparison.png"

    plt.savefig(
        output_file,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("\nQUALITY SCORE CHART GENERATED")
    print("Saved Location:", output_file)

    return output_file

def plot_dimension_comparison(analytics, output_dir):

    dimensions = analytics["dimension_comparison"]

    labels = list(dimensions.keys())

    original_scores = [
        dimensions[name]["before"]
        for name in labels
    ]

    cleaned_scores = [
        dimensions[name]["after"]
        for name in labels
    ]

    x = range(len(labels))
    width = 0.35

    plt.figure(figsize=(10, 6))

    plt.bar(
        [i - width / 2 for i in x],
        original_scores,
        width,
        label="Original"
    )

    plt.bar(
        [i + width / 2 for i in x],
        cleaned_scores,
        width,
        label="Cleaned"
    )

    plt.title("DataGuard AI - Dimension-wise Quality Comparison")
    plt.xlabel("Quality Dimensions")
    plt.ylabel("Quality Score")

    plt.xticks(list(x), labels)

    plt.ylim(0, 110)

    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.4)

    plt.tight_layout()

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "dimension_comparison.png"

    plt.savefig(
        output_file,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("\nDIMENSION COMPARISON CHART GENERATED")
    print("Saved Location:", output_file)

    return output_file

def plot_issue_resolution(analytics, output_dir):

    # Count resolved findings
    resolved_count = sum(
        issue["count"]
        for issue in analytics["resolved_issues"]
    )

    # Calculate remaining original findings
    original_count = analytics["original_issue_count"]

    remaining_count = original_count - resolved_count

    # Count newly detected findings separately
    new_count = sum(
        issue["count"]
        for issue in analytics["new_issues"]
    )

    # Prepare pie chart data
    labels = ["Resolved", "Remaining"]

    values = [
        resolved_count,
        remaining_count
    ]

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "issue_resolution.png"

    plt.figure(figsize=(8, 6))

    if original_count > 0:

        plt.pie(
            values,
            labels=labels,
            autopct="%1.1f%%",
            startangle=90,
            explode=(0.05, 0),
            shadow=False
        )

        plt.title(
            "DataGuard AI - Issue Resolution Analysis"
        )

    else:

        plt.text(
            0.5,
            0.5,
            "No original issues detected",
            ha="center",
            va="center"
        )

        plt.title("DataGuard AI - Issue Resolution Analysis")

    plt.figtext(
        0.5,
        0.02,
        f"Newly detected findings: {new_count}",
        ha="center",
        fontsize=11
    )

    plt.tight_layout()

    plt.savefig(
        output_file,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("\nISSUE RESOLUTION CHART GENERATED")
    print("Saved Location:", output_file)

    return output_file

def plot_cleaning_effectiveness(cleaning_summary, output_dir):

    # Extract metrics from the cleaning summary
    labels = [
        "Total Records",
        "Missing Values",
        "Duplicate Records"
    ]

    original_values = [
        cleaning_summary["original_rows"],
        cleaning_summary["original_missing_values"],
        cleaning_summary["original_duplicates"]
    ]

    cleaned_values = [
        cleaning_summary["cleaned_rows"],
        cleaning_summary["remaining_missing_values"],
        cleaning_summary["remaining_duplicates"]
    ]

    # Prepare bar positions
    x = range(len(labels))
    width = 0.35

    # Create chart
    plt.figure(figsize=(10, 6))

    original_bars = plt.bar(
        [i - width / 2 for i in x],
        original_values,
        width,
        label="Before Cleaning"
    )

    cleaned_bars = plt.bar(
        [i + width / 2 for i in x],
        cleaned_values,
        width,
        label="After Cleaning"
    )

    # Display values above each bar
    for bars in [original_bars, cleaned_bars]:

        for bar in bars:

            height = bar.get_height()

            plt.text(
                bar.get_x() + bar.get_width() / 2,
                height + 0.05,
                str(int(height)),
                ha="center",
                fontsize=10
            )

    # Format chart
    plt.title("DataGuard AI - Cleaning Effectiveness")
    plt.xlabel("Cleaning Metrics")
    plt.ylabel("Number of Records / Findings")

    plt.xticks(list(x), labels)

    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.4)

    plt.tight_layout()

    # Create output directory
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Save chart
    output_file = output_dir / "cleaning_effectiveness.png"

    plt.savefig(
        output_file,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("\nCLEANING EFFECTIVENESS CHART GENERATED")
    print("Saved Location:", output_file)

    return output_file

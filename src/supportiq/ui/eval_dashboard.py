"""Gradio dashboard that runs the evaluation suites and charts the results."""

import gradio as gr
import pandas as pd

from supportiq.evaluation.runner import run_answer_suite, run_retrieval_suite

# Color coding thresholds - Retrieval
MRR_GREEN = 0.9
MRR_AMBER = 0.75
NDCG_GREEN = 0.9
NDCG_AMBER = 0.75
COVERAGE_GREEN = 90.0
COVERAGE_AMBER = 75.0

# Color coding thresholds - Answer (1-5 scale)
ANSWER_GREEN = 4.5
ANSWER_AMBER = 4.0


def get_color(value: float, metric_type: str) -> str:
    """Get color based on metric value and type."""
    if metric_type == "mrr":
        if value >= MRR_GREEN:
            return "green"
        elif value >= MRR_AMBER:
            return "orange"
        else:
            return "red"
    elif metric_type == "ndcg":
        if value >= NDCG_GREEN:
            return "green"
        elif value >= NDCG_AMBER:
            return "orange"
        else:
            return "red"
    elif metric_type == "coverage":
        if value >= COVERAGE_GREEN:
            return "green"
        elif value >= COVERAGE_AMBER:
            return "orange"
        else:
            return "red"
    elif metric_type in ["accuracy", "completeness", "relevance"]:
        if value >= ANSWER_GREEN:
            return "green"
        elif value >= ANSWER_AMBER:
            return "orange"
        else:
            return "red"
    return "black"


def format_metric_html(
    label: str,
    value: float,
    metric_type: str,
    is_percentage: bool = False,
    score_format: bool = False,
) -> str:
    """Format a metric with color coding."""
    color = get_color(value, metric_type)
    if is_percentage:
        value_str = f"{value:.1f}%"
    elif score_format:
        value_str = f"{value:.2f}/5"
    else:
        value_str = f"{value:.4f}"
    return f"""
    <div style="margin: 10px 0; padding: 15px; background-color: #f5f5f5; border-radius: 8px; border-left: 5px solid {color};">
        <div style="font-size: 14px; color: #666; margin-bottom: 5px;">{label}</div>
        <div style="font-size: 28px; font-weight: bold; color: {color};">{value_str}</div>
    </div>
    """


COMPLETE_BANNER = """
        <div style="margin-top: 20px; padding: 10px; background-color: #d4edda; border-radius: 5px; text-align: center; border: 1px solid #c3e6cb;">
            <span style="font-size: 14px; color: #155724; font-weight: bold;">✓ Evaluation Complete: {count} tests</span>
        </div>
        <div style="margin-top: 8px; font-size: 13px; color: #666; text-align: center;">Saved to {saved_to}</div>"""


def run_retrieval_evaluation(progress=gr.Progress()):
    """Run retrieval evaluation and return the summary HTML and per-category chart data."""
    run = run_retrieval_suite(lambda value, count: progress(value, desc=f"Evaluating test {count}..."))
    avg = run["averages"]

    # Create final summary metrics HTML
    final_html = f"""
    <div style="padding: 0;">
        {format_metric_html("Mean Reciprocal Rank (MRR)", avg["mrr"], "mrr")}
        {format_metric_html("Normalized DCG (nDCG)", avg["ndcg"], "ndcg")}
        {format_metric_html("Keyword Coverage", avg["keyword_coverage"], "coverage", is_percentage=True)}
        {COMPLETE_BANNER.format(count=run["tests"], saved_to=run["saved_to"])}
    </div>
    """

    # Create final bar chart data
    df = pd.DataFrame(
        [{"Category": cat, "Average MRR": value} for cat, value in run["by_category"]["mrr"].items()]
    )
    return final_html, df


def run_answer_evaluation(progress=gr.Progress()):
    """Run answer evaluation and return the summary HTML and per-category chart data."""
    run = run_answer_suite(lambda value, count: progress(value, desc=f"Evaluating test {count}..."))
    avg = run["averages"]

    # Create final summary metrics HTML
    final_html = f"""
    <div style="padding: 0;">
        {format_metric_html("Accuracy", avg["accuracy"], "accuracy", score_format=True)}
        {format_metric_html("Completeness", avg["completeness"], "completeness", score_format=True)}
        {format_metric_html("Relevance", avg["relevance"], "relevance", score_format=True)}
        {COMPLETE_BANNER.format(count=run["tests"], saved_to=run["saved_to"])}
    </div>
    """

    # Create final bar chart data
    df = pd.DataFrame(
        [{"Category": cat, "Average Accuracy": value} for cat, value in run["by_category"]["accuracy"].items()]
    )
    return final_html, df


def main():
    """Launch the Gradio evaluation app."""
    theme = gr.themes.Soft(font=["Inter", "system-ui", "sans-serif"])

    with gr.Blocks(title="RAG Evaluation Dashboard") as app:
        gr.Markdown("# 📊 RAG Evaluation Dashboard")
        gr.Markdown("Evaluate retrieval and answer quality for the SupportIQ RAG system")

        # RETRIEVAL SECTION
        gr.Markdown("## 🔍 Retrieval Evaluation")

        retrieval_button = gr.Button("Run Evaluation", variant="primary", size="lg")

        with gr.Row():
            with gr.Column(scale=1):
                retrieval_metrics = gr.HTML(
                    "<div style='padding: 20px; text-align: center; color: #999;'>Click 'Run Evaluation' to start</div>"
                )

            with gr.Column(scale=1):
                retrieval_chart = gr.BarPlot(
                    x="Category",
                    y="Average MRR",
                    title="Average MRR by Category",
                    y_lim=[0, 1],
                    x_label_angle=-45,
                    sort="-y",
                    height=520,
                )

        # ANSWERING SECTION
        gr.Markdown("## 💬 Answer Evaluation")

        answer_button = gr.Button("Run Evaluation", variant="primary", size="lg")

        with gr.Row():
            with gr.Column(scale=1):
                answer_metrics = gr.HTML(
                    "<div style='padding: 20px; text-align: center; color: #999;'>Click 'Run Evaluation' to start</div>"
                )

            with gr.Column(scale=1):
                answer_chart = gr.BarPlot(
                    x="Category",
                    y="Average Accuracy",
                    title="Average Accuracy by Category",
                    y_lim=[1, 5],
                    x_label_angle=-45,
                    sort="-y",
                    height=520,
                )

        # Wire up the evaluations
        retrieval_button.click(
            fn=run_retrieval_evaluation,
            outputs=[retrieval_metrics, retrieval_chart],
        )

        answer_button.click(
            fn=run_answer_evaluation,
            outputs=[answer_metrics, answer_chart],
        )

    app.launch(inbrowser=True, theme=theme)


if __name__ == "__main__":
    main()

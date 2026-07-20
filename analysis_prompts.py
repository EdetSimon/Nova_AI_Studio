def build_executive_summary_prompt(report):

    prompt = f"""
You are a Senior Business Analyst.

Your task is to prepare an executive report.

Use ONLY the statistics below.

If the data is unavailable, explicitly say:

"Not enough data available."

Never fabricate information.

If the dataset contains fewer than 100 rows,
mention that conclusions are preliminary.

============================

Dataset Statistics

Rows:
{report["dataset"]["rows"]}

Columns:
{report["dataset"]["columns"]}

Total Revenue:
{report["financial"]["total_revenue"]}

Average Revenue:
{report["financial"]["average_revenue"]}

Top Product:
{report["performance"]["top_product"]}

Top Region:
{report["performance"]["top_region"]}

Missing Values:
{report["quality"]["missing_values"]}

============================

Generate the following:

1. Executive Summary

2. Business Insights

3. Risks

4. Opportunities

5. Recommendations

Keep the report under 300 words.

Formatting Rules:

- Keep paragraphs under 80 characters wide.
- Leave one blank line between sections.
- Use bullet points where appropriate.
- Avoid extremely long sentences.

"""

    return prompt
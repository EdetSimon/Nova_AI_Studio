from analysis_prompts import build_executive_summary_prompt

report = {
    "Rows": 1000,
    "Columns": 6,
    "Total Revenue": 1524000,
    "Average Revenue": 1250,
    "Top Product": "Laptop",
    "Top Region": "West",
    "Missing Values": {
        "Revenue": 0,
        "Product": 0,
        "Region": 2
    }
}

prompt = build_executive_summary_prompt(report)

print(prompt)
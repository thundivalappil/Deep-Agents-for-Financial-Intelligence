from dataclasses import dataclass, field
from pathlib import Path

@dataclass
class Settings:
    financial_sheet_name: str = "Financials"
    year_row: int = 2
    label_col: int = 1
    first_data_col: int = 2
    last_data_col: int = 11
    output_report_name: str = "deep_financial_agents_report.md"
    output_json_name: str = "deep_financial_agents_answers.json"
    neutral_signal_score: float = 0.50
    question_count: int = 10
    expected_labels: tuple[str, ...] = (
        "Net Sales",
        "Operating Profit",
        "Adjusted Net Profit",
        "Total Assets",
        "Total Debt",
        "Total Shareholders Funds",
        "Total Current Assets",
        "Total Current Liabilities",
        "Cash and Bank",
        "Inventories",
        "Sundry Debtors",
    )

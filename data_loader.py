from __future__ import annotations
from pathlib import Path
import pandas as pd
import openpyxl
from .config import Settings

class FinancialWorkbookLoader:
    def __init__(self, path: Path, settings: Settings | None = None) -> None:
        self.path = Path(path)
        self.settings = settings or Settings()

    def load(self) -> pd.DataFrame:
        if not self.path.exists():
            raise FileNotFoundError(f"Workbook not found: {self.path}")

        wb = openpyxl.load_workbook(self.path, data_only=True)
        if self.settings.financial_sheet_name not in wb.sheetnames:
            raise KeyError(f"Sheet '{self.settings.financial_sheet_name}' not found in workbook.")

        ws = wb[self.settings.financial_sheet_name]

        years_desc = [
            ws.cell(self.settings.year_row, c).value
            for c in range(self.settings.first_data_col, self.settings.last_data_col + 1)
        ]
        years = list(reversed(years_desc))

        labels: list[tuple[int, str]] = []
        for r in range(1, ws.max_row + 1):
            raw = ws.cell(r, self.settings.label_col).value
            if raw is not None:
                labels.append((r, str(raw).strip()))

        data: dict[str, list[float | int | str | None]] = {}
        for row, label in labels:
            vals = [ws.cell(row, c).value for c in range(self.settings.first_data_col, self.settings.last_data_col + 1)]
            data[label] = list(reversed(vals))

        frame = pd.DataFrame(data, index=years).sort_index()
        return frame

    def validate(self, frame: pd.DataFrame) -> None:
        missing = [label for label in self.settings.expected_labels if label not in frame.columns]
        if missing:
            raise ValueError(f"Missing required labels in workbook: {missing}")

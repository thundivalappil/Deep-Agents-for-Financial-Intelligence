from __future__ import annotations
from pathlib import Path
import json

class ReportGenerator:
    def write_markdown(self, output_path: Path, answers: list[dict]) -> Path:
        lines = [
            "# Deep Financial Agents — Professional Q&A Narrative",
            "",
            "This report is generated from the uploaded workbook and structured as a board-style, AI-CFO narrative.",
            "",
        ]
        for item in answers:
            lines.append(f"## {item['headline']}")
            lines.append(item["answer"])
            lines.append("")
        output_path.write_text("\n".join(lines), encoding="utf-8")
        return output_path

    def write_json(self, output_path: Path, answers: list[dict]) -> Path:
        output_path.write_text(json.dumps(answers, indent=2), encoding="utf-8")
        return output_path

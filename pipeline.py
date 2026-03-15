from __future__ import annotations
from pathlib import Path
from .config import Settings
from .data_loader import FinancialWorkbookLoader
from .metrics_engine import MetricsEngine
from .signals import SignalProvider
from .narrative_engine import NarrativeEngine
from .report_generator import ReportGenerator

class DeepFinancialAgentsPipeline:
    def __init__(self, input_path: Path, output_dir: Path) -> None:
        self.settings = Settings()
        self.input_path = Path(input_path)
        self.output_dir = Path(output_dir)

    def run(self) -> dict[str, str]:
        self.output_dir.mkdir(parents=True, exist_ok=True)

        loader = FinancialWorkbookLoader(self.input_path, self.settings)
        raw = loader.load()
        loader.validate(raw)

        metrics = MetricsEngine().build(raw)
        signals = SignalProvider().load()
        answers = NarrativeEngine().build_answers(metrics, signals)

        reporter = ReportGenerator()
        report_path = reporter.write_markdown(
            self.output_dir / self.settings.output_report_name,
            answers,
        )
        json_path = reporter.write_json(
            self.output_dir / self.settings.output_json_name,
            answers,
        )

        return {
            "report_path": str(report_path),
            "json_path": str(json_path),
        }

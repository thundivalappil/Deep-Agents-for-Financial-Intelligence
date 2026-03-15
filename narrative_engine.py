from __future__ import annotations
import math
import pandas as pd
from .signals import ExternalSignals

def _pct(x: float) -> str:
    if x is None or pd.isna(x):
        return "n/a"
    return f"{x*100:.1f}%"

def _num(x: float) -> str:
    if x is None or pd.isna(x):
        return "n/a"
    return f"{x:,.0f}"

class NarrativeEngine:
    def build_answers(self, metrics: pd.DataFrame, signals: ExternalSignals) -> list[dict]:
        latest_year = int(metrics.index.max())
        base_year = int(metrics.index.min())
        latest = metrics.loc[latest_year]
        base = metrics.loc[base_year]

        answers = []

        answers.append({
            "headline": "1. Is growth still translating into financial quality?",
            "answer": (
                f"Revenue increased from {_num(base['net_sales'])} in {base_year} to {_num(latest['net_sales'])} in {latest_year}, "
                f"while operating margin improved from {_pct(base['operating_margin'])} to {_pct(latest['operating_margin'])}. "
                f"Net margin also strengthened from {_pct(base['net_margin'])} to {_pct(latest['net_margin'])}. "
                f"The quality message is positive, but asset growth outpaced sales productivity, so future growth should be judged on capital efficiency as much as on topline expansion."
            )
        })

        answers.append({
            "headline": "2. How resilient is profitability?",
            "answer": (
                f"Profitability looks resilient on the historical evidence. Operating profit rose from {_num(base['operating_profit'])} "
                f"to {_num(latest['operating_profit'])}, and the latest operating margin remains materially above the early-year level. "
                f"That suggests stronger pricing power, efficiency, or business mix than in the earlier period."
            )
        })

        answers.append({
            "headline": "3. Is leverage becoming safer or riskier?",
            "answer": (
                f"Leverage appears safer in structural terms. Debt-to-equity moved from {base['de_ratio']:.2f}x in {base_year} "
                f"to {latest['de_ratio']:.2f}x in {latest_year}. Equity growth has outpaced debt growth over the long range. "
                f"A live deep-agent layer would still monitor refinancing risk, rate sensitivity, and covenant pressure continuously."
            )
        })

        answers.append({
            "headline": "4. What is the biggest balance-sheet warning?",
            "answer": (
                f"The main warning is working-capital pressure. Current ratio moved from {base['current_ratio']:.2f}x to "
                f"{latest['current_ratio']:.2f}x, and latest working capital stands at {_num(latest['working_capital'])}. "
                f"Negative working capital can be manageable in some models, but it raises the importance of treasury control, supplier terms, and cash-conversion discipline."
            )
        })

        answers.append({
            "headline": "5. Is cash cushioning adequate?",
            "answer": (
                f"Absolute cash increased from {_num(base['cash'])} to {_num(latest['cash'])}, which is constructive. "
                f"However, the latest cash ratio is {latest['cash_ratio']:.2f}x, so the business still depends on active liquidity management rather than passive cash comfort."
            )
        })

        answers.append({
            "headline": "6. Is asset deployment getting stronger?",
            "answer": (
                f"Not yet. Asset turnover fell from {base['asset_turnover']:.2f}x in {base_year} to {latest['asset_turnover']:.2f}x in {latest_year}. "
                f"That means the balance sheet has become heavier relative to revenue generation. Management should test whether this reflects strategic investment, idle capacity, or weakening capital productivity."
            )
        })

        answers.append({
            "headline": "7. Are returns still attractive?",
            "answer": (
                f"Yes, returns remain meaningful. In {latest_year}, ROA is {_pct(latest['roa'])} and ROE is {_pct(latest['roe'])}. "
                f"The key question for the future is whether these returns can be sustained if external conditions tighten or if asset intensity remains elevated."
            )
        })

        answers.append({
            "headline": "8. What would a deep-agent layer add beyond this historical read?",
            "answer": (
                f"A deep-agent layer would enrich the workbook with live external signals: macro score {signals.macro_score:.2f}, "
                f"country-risk score {signals.country_risk_score:.2f}, supply-chain score {signals.supply_chain_score:.2f}, "
                f"sector-trend score {signals.sector_trend_score:.2f}, and valuation-temperature score {signals.valuation_temperature:.2f}. "
                f"In production, those feeds would continuously re-rate margins, liquidity stress, valuation, and capital-allocation decisions."
            )
        })

        answers.append({
            "headline": "9. What is the board-level takeaway?",
            "answer": (
                f"The company looks profitable and materially stronger on shareholder capitalization than in the early years, "
                f"but the next value-creation frontier is not scale alone. It is capital productivity, liquidity resilience, and scenario discipline."
            )
        })

        answers.append({
            "headline": "10. AI CFO vs Traditional CFO, based on this case",
            "answer": (
                f"A traditional CFO would review this pack periodically and refresh assumptions manually. "
                f"A Deep Financial Agent architecture would monitor the same financial base continuously, connect it to live external signals, "
                f"challenge assumptions automatically, and regenerate the board narrative the moment conditions shift. "
                f"That is the strategic leap from reporting finance to live financial intelligence."
            )
        })

        return answers

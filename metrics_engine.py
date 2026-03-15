from __future__ import annotations
import numpy as np
import pandas as pd

def safe_cagr(start: float, end: float, periods: int) -> float:
    if periods <= 0 or pd.isna(start) or pd.isna(end) or start <= 0 or end <= 0:
        return np.nan
    return (end / start) ** (1 / periods) - 1

class MetricsEngine:
    def build(self, raw: pd.DataFrame) -> pd.DataFrame:
        frame = pd.DataFrame(index=raw.index)
        cols = {
            "net_sales": "Net Sales",
            "operating_profit": "Operating Profit",
            "net_profit": "Adjusted Net Profit",
            "total_assets": "Total Assets",
            "total_debt": "Total Debt",
            "shareholders_funds": "Total Shareholders Funds",
            "current_assets": "Total Current Assets",
            "current_liabilities": "Total Current Liabilities",
            "cash": "Cash and Bank",
            "inventory": "Inventories",
            "receivables": "Sundry Debtors",
        }
        for new_col, src in cols.items():
            frame[new_col] = pd.to_numeric(raw[src], errors="coerce")

        frame["operating_margin"] = frame["operating_profit"] / frame["net_sales"]
        frame["net_margin"] = frame["net_profit"] / frame["net_sales"]
        frame["de_ratio"] = frame["total_debt"] / frame["shareholders_funds"]
        frame["current_ratio"] = frame["current_assets"] / frame["current_liabilities"]
        frame["cash_ratio"] = frame["cash"] / frame["current_liabilities"]
        frame["working_capital"] = frame["current_assets"] - frame["current_liabilities"]
        frame["roa"] = frame["net_profit"] / frame["total_assets"]
        frame["roe"] = frame["net_profit"] / frame["shareholders_funds"]
        frame["asset_turnover"] = frame["net_sales"] / frame["total_assets"]
        frame["sales_yoy"] = frame["net_sales"].pct_change()
        frame["profit_yoy"] = frame["net_profit"].pct_change()
        frame["sales_cagr"] = np.nan
        frame["profit_cagr"] = np.nan
        frame["asset_cagr"] = np.nan

        if len(frame) >= 2:
            periods = len(frame) - 1
            frame.loc[frame.index[-1], "sales_cagr"] = safe_cagr(frame["net_sales"].iloc[0], frame["net_sales"].iloc[-1], periods)
            frame.loc[frame.index[-1], "profit_cagr"] = safe_cagr(frame["net_profit"].iloc[0], frame["net_profit"].iloc[-1], periods)
            frame.loc[frame.index[-1], "asset_cagr"] = safe_cagr(frame["total_assets"].iloc[0], frame["total_assets"].iloc[-1], periods)

        return frame

# Deep Financial Agents — Modular Python Research Stack

This repository contains a professional modular starter architecture for answering high-value CFO questions from uploaded financial statements.

## What this package does
- Loads historical financial data from the uploaded workbook.
- Computes core finance ratios and trend signals.
- Routes ten strategic questions through a question engine.
- Generates polished narrative answers grounded in the workbook.
- Keeps a clean extension point for future live macro, country, industry, and supply-chain connectors.

## Current mode
This package is grounded in the uploaded workbook `Financials.xlsx`.

## Future-ready mode
To make the architecture fully live, attach external connectors in:
- `signals/live_signals.py`
- `agents/macro_agent.py`
- `agents/country_agent.py`
- `agents/supply_chain_agent.py`
- `agents/sector_agent.py`

## Run
```bash
python run_deep_agents.py --input /path/to/Financials.xlsx --output ./output
```

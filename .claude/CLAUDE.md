# Finance-Analysis

META stock pitch (`Meta_Platforms_Stock_Pitch.pdf`) and its scenario Monte Carlo.

- Run: `pip install numpy pandas matplotlib && python meta_monte_carlo_analysis.py` (reads `META_monthly_5y.csv`, saves `META_scenario_MC_12M.png`).
- If the script changes, rerun it and update the README table and chart.

## Rules for every session
- Commits use the repo owner identity: `git config user.name Askaaarrr` and `git config user.email 253550642+Askaaarrr@users.noreply.github.com`. No Co-Authored-By, Claude-Session or "Generated with Claude" lines. A hook in `.claude/settings.json` blocks such commits.
- README and docs: first person, plain English, no AI copywriting phrases, no emoji, no em dashes. Keep existing info blocks unless the owner agrees to remove them.
- State only real data sources (Yahoo Finance, company filings).

## Subagents (.claude/agents)
- data-fetcher: prices/fundamentals to CSV. fact-checker: verify numbers before publishing. code-reviewer: read-only review before commits.

# Meta Platforms (META) stock pitch with a scenario Monte Carlo

Equity pitch on Meta Platforms (`Meta_Platforms_Stock_Pitch.pdf`) and the script behind its 12-month price
distribution.

`meta_monte_carlo_analysis.py` takes five years of monthly META closes (`META_monthly_5y.csv`), estimates
historical volatility from log returns and simulates 20,000 twelve-month paths under three regimes:

| Scenario | 12m target | Weight | Volatility |
|---|---:|---:|---|
| Base | $640 | 60% | historical |
| Bull | $680 | 25% | 0.95 x historical |
| Bear | $445 | 15% | 1.25 x historical |

Each path draws its regime first, so the result is a mixture distribution rather than one lognormal. The script
prints the mean, median and quantiles of the terminal price and the probabilities of reaching the base and bull
targets or falling to the bear case, and saves the fan chart `META_scenario_MC_12M.png`.

```
pip install numpy pandas matplotlib
python meta_monte_carlo_analysis.py
```

![12-month scenario Monte Carlo](META_scenario_MC_12M.png)

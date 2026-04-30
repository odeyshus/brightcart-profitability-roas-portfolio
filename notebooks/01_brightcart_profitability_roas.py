# %%
# BrightCart Profitability + ROAS (Portfolio Notebook)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

from src.analysis import load_data, build_profitability_tables, build_marketing_tables

sns.set_theme(style='whitegrid')

project_root = Path('..')
products, orders, marketing = load_data(project_root / 'data')

cat, chan, returns = build_profitability_tables(orders)
platform, month = build_marketing_tables(marketing)

cat_sorted = cat.sort_values('profit_margin', ascending=False)
chan_sorted = chan.sort_values('profit_per_order', ascending=False)
platform_sorted = platform.sort_values('roas', ascending=False)

cat_sorted.head(10)

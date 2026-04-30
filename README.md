<<<<<<< HEAD
# brightcart-profitability-roas-portfolio
=======
# BrightCart Profitability and Marketing ROAS Analysis

A portfolio-style analytics project analyzing BrightCart's unit economics and marketing efficiency across **product categories**, **sales channels**, and **ad platforms**.

## Business questions

1. Which product categories are truly profitable after costs, discounts, and returns?
2. Which sales channels have the best profit per order after platform and transaction fees?
3. What is the return rate by category and channel, and how much revenue is lost to returns?
4. Which marketing platforms deliver the best ROAS?
5. If marketing spend must be cut by 20 percent, where should reductions come from?

## Data

- `data/raw/orders.csv` order-level transactions with revenues, costs, fees, and returns
- `data/raw/products.csv` product catalog with category and cost data
- `data/raw/marketing.csv` monthly marketing spend and attributed revenue

## Key definitions

- `profit = net_revenue - total_costs`
- `profit_margin = profit / net_revenue` when `net_revenue > 0`
- `return_rate = returned_orders / total_orders`
- `ROAS = revenue_attributed / spend`

## Headline results from this dataset

- Total orders: **2000**
- Total net revenue: **$236,318.37**
- Total profit: **$56,333.83**
- Overall profit margin: **23.8%**
- Overall return rate: **7.2%**
- Refund amount total (proxy for revenue lost to returns): **$20,582.45**

## Outputs

Processed tables are in `data/processed/`:

- `category_profitability.csv`
- `channel_profitability.csv`
- `returns_by_category_channel.csv`
- `marketing_platform_summary.csv`
- `marketing_month_summary.csv`
- `marketing_20pct_cut_plan.csv`

## How to run

Create a virtual environment, install requirements, then run the notebook:

```bash
python -m venv .venv
source .venv/bin/activate  # on Windows use .venv\Scripts\activate
pip install -r requirements.txt
```

Open `notebooks/01_brightcart_profitability_roas.ipynb` (or run the python script version included).
>>>>>>> 368fd68 (BrightCart profitability and ROAS analysis (portfolio))

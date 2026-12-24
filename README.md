# BrightCart Profitability and Marketing ROAS Analysis

An analysis of BrightCart's profit per order and marketing return, broken down by product category, sales channel and ad platform.

## Business questions

1. Which product categories make a profit after costs, discounts and returns?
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

Create a virtual environment and install the requirements, then run the script from the `notebooks` folder.

**macOS or Linux**

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd notebooks
PYTHONPATH=.. python 01_brightcart_profitability_roas.py
```

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cd notebooks
$env:PYTHONPATH = ".."
python 01_brightcart_profitability_roas.py
```

The script builds the tables in memory and prints nothing. The finished tables are in `data/processed/`.

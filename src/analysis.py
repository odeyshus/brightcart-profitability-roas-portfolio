import pandas as pd
import numpy as np


def load_data(data_dir):
    products = pd.read_csv(data_dir / 'raw' / 'products.csv')
    orders = pd.read_csv(data_dir / 'raw' / 'orders.csv')
    marketing = pd.read_csv(data_dir / 'raw' / 'marketing.csv')
    orders['order_date'] = pd.to_datetime(orders['order_date'], errors='coerce')
    marketing['month'] = pd.to_datetime(marketing['month'], errors='coerce')
    return products, orders, marketing


def build_profitability_tables(orders):
    df = orders.copy()
    df['returned_flag'] = df['returned'].astype(str).str.lower().isin(['1','true','yes','y'])
    df['profit_margin'] = np.where(df['net_revenue'] > 0, df['profit'] / df['net_revenue'], np.nan)

    cat = (
        df.groupby('primary_category', dropna=False)
        .agg(
            orders=('order_id','count'),
            gross_revenue=('gross_revenue','sum'),
            net_revenue=('net_revenue','sum'),
            discounts=('discount_amount','sum'),
            product_cost=('product_cost','sum'),
            shipping_cost=('shipping_cost','sum'),
            platform_fee=('platform_fee','sum'),
            transaction_fee=('transaction_fee','sum'),
            total_costs=('total_costs','sum'),
            profit=('profit','sum'),
            returned_orders=('returned_flag','sum'),
            refund_amount=('refund_amount','sum')
        )
        .reset_index()
    )
    cat['return_rate'] = cat['returned_orders'] / cat['orders']
    cat['profit_margin'] = np.where(cat['net_revenue'] > 0, cat['profit'] / cat['net_revenue'], np.nan)
    cat['profit_per_order'] = cat['profit'] / cat['orders']

    chan = (
        df.groupby('channel', dropna=False)
        .agg(
            orders=('order_id','count'),
            gross_revenue=('gross_revenue','sum'),
            net_revenue=('net_revenue','sum'),
            discounts=('discount_amount','sum'),
            product_cost=('product_cost','sum'),
            shipping_cost=('shipping_cost','sum'),
            platform_fee=('platform_fee','sum'),
            transaction_fee=('transaction_fee','sum'),
            total_costs=('total_costs','sum'),
            profit=('profit','sum'),
            returned_orders=('returned_flag','sum'),
            refund_amount=('refund_amount','sum')
        )
        .reset_index()
    )
    chan['return_rate'] = chan['returned_orders'] / chan['orders']
    chan['profit_margin'] = np.where(chan['net_revenue'] > 0, chan['profit'] / chan['net_revenue'], np.nan)
    chan['profit_per_order'] = chan['profit'] / chan['orders']

    returns = (
        df.groupby(['primary_category','channel'], dropna=False)
        .agg(
            orders=('order_id','count'),
            returned_orders=('returned_flag','sum'),
            net_revenue=('net_revenue','sum'),
            refund_amount=('refund_amount','sum'),
            profit=('profit','sum')
        )
        .reset_index()
    )
    returns['return_rate'] = returns['returned_orders'] / returns['orders']

    return cat, chan, returns


def build_marketing_tables(marketing):
    df = marketing.copy()
    for col in ['spend','impressions','clicks','conversions','revenue_attributed']:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    platform = (
        df.groupby('platform', dropna=False)
        .agg(spend=('spend','sum'), revenue_attributed=('revenue_attributed','sum'), conversions=('conversions','sum'), clicks=('clicks','sum'))
        .reset_index()
    )
    platform['roas'] = np.where(platform['spend']>0, platform['revenue_attributed']/platform['spend'], np.nan)
    platform['cpa'] = np.where(platform['conversions']>0, platform['spend']/platform['conversions'], np.nan)
    platform['cpc'] = np.where(platform['clicks']>0, platform['spend']/platform['clicks'], np.nan)

    month = (
        df.groupby('month', dropna=False)
        .agg(spend=('spend','sum'), revenue_attributed=('revenue_attributed','sum'), conversions=('conversions','sum'))
        .reset_index()
        .sort_values('month')
    )
    month['roas'] = np.where(month['spend']>0, month['revenue_attributed']/month['spend'], np.nan)

    return platform, month

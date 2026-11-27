# E-commerce & Accounting Format Converter (Python SDK)

Normalize raw e-commerce CSV orders and convert data between CSV, JSON, and XML in Python using the [E-commerce & Accounting Format Converter API](https://rapidapi.com/medhakamath/api/e-commerce-accounting-format-converter).

## Installation
```bash
pip install ecommerce-accounting-converter
```

## Quick Start
1. Get a free API key from [RapidAPI](https://rapidapi.com/medhakamath/api/e-commerce-accounting-format-converter).
2. Run either endpoint in a few lines of Python:

```python
from ecommerce_accounting_converter import EcommerceAccountingClient

client = EcommerceAccountingClient(api_key="YOUR_RAPIDAPI_KEY")

# 1. Normalize raw e-commerce CSV orders
csv_orders = """order_id,date,customer_email,subtotal,tax,shipping,currency
ORD-1001,2026-11-15,buyer@example.com,120.00,12.00,5.00,USD
ORD-1002,2026-11-15,jane@example.com,85.50,8.55,0.00,USD"""

normalized = client.normalize_orders(csv_data=csv_orders, default_tax_rate=0)
print(normalized)

# 2. Convert CSV data into XML
raw_csv = """order_id,amount,status
ORD-101,149.99,paid
ORD-102,75.00,paid"""

converted = client.convert_format(
    data=raw_csv,
    source_format="csv",
    target_format="xml",
    root_tag="orders"
)
print(converted)
```

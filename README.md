# E-Commerce & Accounting Format Converter (Python SDK & REST API)

Convert raw Shopify, WooCommerce, and Stripe order exports (CSV or JSON) into normalized accounting JSON, CSV, or XML payloads with automatic subtotal, tax (VAT/GST), and gross revenue summaries—ideal for Zapier, Make, n8n workflows, and ERP/accounting integrations (QuickBooks, Xero, Zoho Books, Tally).

* 🔗 **Get your free API key:** [E-Commerce & Accounting Format Converter on RapidAPI](https://rapidapi.com/medhakamath/api/e-commerce-accounting-format-converter) *(100 free requests/month)*
* 📦 **Official Python SDK (PyPI):** [ecommerce-accounting-converter on PyPI](https://pypi.org/project/ecommerce-accounting-converter/)

---

## Endpoints
* **`POST /v1/normalize-orders`** — Standardizes messy order CSV/JSON columns and calculates net subtotals, tax (VAT/GST), shipping, and gross revenue totals.
* **`POST /v1/convert-format`** — Converts structured records cleanly between JSON, CSV, and XML (with custom `root_tag` support) for ERP, Tally, or QuickBooks imports.

---

## Option 1: Quick Start with Official Python SDK (Recommended)

Install the wrapper directly from PyPI:

```bash
pip install ecommerce-accounting-converter
```

### Normalize Orders & Convert to XML in Python

```python
from ecommerce_accounting_converter import EcommerceAccountingClient

client = EcommerceAccountingClient(api_key="YOUR_RAPIDAPI_KEY")

# 1. Normalize raw e-commerce CSV orders
csv_orders = """order_id,date,customer_email,subtotal,tax,shipping,currency
ORD-1001,2026-11-15,buyer@example.com,120.00,12.00,5.00,USD
ORD-1002,2026-11-15,jane@example.com,85.50,8.55,0.00,USD"""

normalized = client.normalize_orders(
    csv_data=csv_orders,
    default_tax_rate=0.0
)
print(normalized)

# 2. Convert CSV data into XML for ERP/accounting import
raw_csv = """order_id,amount,status
ORD-101,149.99,paid
ORD-102,75.00,paid"""

xml_output = client.convert_format(
    data=raw_csv,
    source_format="csv",
    target_format="xml",
    root_tag="orders"
)
print(xml_output)
```

---

## Option 2: Direct REST API (`requests` / No-Code Webhooks)

If you prefer calling the HTTP endpoint directly (or from Zapier, Make, or n8n):

```python
import requests

url = "https://rapidapi.com"

payload = {
    "csv_data": "order_id,date,customer_email,subtotal,tax,shipping,currency\nORD-1001,2026-11-15,buyer@example.com,120.00,12.00,5.00,USD",
    "default_tax_rate": 0.0
}

headers = {
    "content-type": "application/json",
    "x-rapidapi-key": "YOUR_RAPIDAPI_KEY",
    "x-rapidapi-host": "e-commerce-accounting-format-converter.p.rapidapi.com"
}

response = requests.post(url, json=payload, headers=headers)
print(response.json())
```

---

## Sample Response (`/v1/normalize-orders`)

```json
{
  "summary": {
    "order_count": 1,
    "total_net_sales": 120.0,
    "total_tax_collected": 12.0,
    "total_gross_revenue": 137.0
  },
  "accounting_entries": [
    {
      "order_id": "ORD-1001",
      "date": "2026-11-15",
      "customer_email": "buyer@example.com",
      "currency": "USD",
      "net_subtotal": 120.0,
      "tax_amount": 12.0,
      "shipping_amount": 5.0,
      "gross_total": 137.0
    }
  ]
}
```

---

## License
MIT — Free to use in personal and commercial projects. Powered by [E-Commerce & Accounting Format Converter on RapidAPI](https://rapidapi.com/medhakamath/api/e-commerce-accounting-format-converter).

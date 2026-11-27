import os
from ecommerce_accounting_converter import EcommerceAccountingClient

# Load your RapidAPI key and run sample order normalization and XML conversion
API_KEY = os.getenv("RAPIDAPI_KEY", "YOUR_RAPIDAPI_KEY")
client = EcommerceAccountingClient(api_key=API_KEY)
sample_csv = "..." # Full CSV and implementation details available in the repository documentation

import requests
from typing import Any, Dict, Union


class ConverterAPIError(Exception):
    """Raised when the E-commerce & Accounting Format Converter API returns an error."""
    pass


class EcommerceAccountingClient:
    """Official Python wrapper for the E-commerce & Accounting Format Converter API."""

    def __init__(
        self,
        api_key: str,
        host: str = "e-commerce-accounting-format-converter.p.rapidapi.com",
        timeout: int = 20,
    ):
        if not api_key:
            raise ValueError("A valid RapidAPI key is required.")
        self.base_url = f"https://{host}"
        self.timeout = timeout
        self.headers = {
            "x-rapidapi-key": api_key,
            "x-rapidapi-host": host,
            "Content-Type": "application/json",
        }

    def _post(self, endpoint: str, payload: Dict[str, Any]) -> Union[Dict[str, Any], str]:
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        try:
            response = requests.post(
                url=url,
                headers=self.headers,
                json=payload,
                timeout=self.timeout,
            )
            response.raise_for_status()
            content_type = response.headers.get("Content-Type", "")
            if "application/json" in content_type:
                return response.json()
            try:
                return response.json()
            except ValueError:
                return response.text
        except requests.exceptions.HTTPError as e:
            raise ConverterAPIError(
                f"API HTTP Error ({response.status_code}): {response.text}"
            ) from e
        except requests.exceptions.RequestException as e:
            raise ConverterAPIError(f"Network error connecting to RapidAPI: {e}") from e


    def normalize_orders(
        self,
        csv_data: str,
        default_tax_rate: Union[int, float] = 0,
    ) -> Dict[str, Any]:
        """
        Normalize raw CSV order data into a standardized accounting schema.

        Args:
            csv_data: Raw CSV string containing order columns (e.g., order_id, date, subtotal, tax, etc.).
            default_tax_rate: Fallback tax rate if tax is missing in rows (default: 0).
        """
        payload = {
            "csv_data": csv_data,
            "default_tax_rate": default_tax_rate,
        }
        return self._post("/v1/normalize-orders", payload)

    def convert_format(
        self,
        data: str,
        source_format: str,
        target_format: str,
        root_tag: str = "orders",
    ) -> Union[Dict[str, Any], str]:
        """
        Convert structured data between formats (e.g., CSV, JSON, XML).

        Args:
            data: Input data string (such as raw CSV, JSON, or XML text).
            source_format: Format of the input data (e.g., "csv", "json", "xml").
            target_format: Desired output format (e.g., "xml", "json", "csv").
            root_tag: Root XML element name when converting to XML (default: "orders").
        """
        payload = {
            "data": data,
            "source_format": source_format,
            "target_format": target_format,
            "root_tag": root_tag,
        }
        return self._post("/v1/convert-format", payload)

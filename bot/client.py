"""
client.py - Handles all communication with the Binance Futures Testnet API.
Signs requests and sends them using the requests library.
"""

import time
import hmac
import hashlib
import requests
from bot.logging_config import setup_logger

# Testnet base URL
BASE_URL = "https://testnet.binancefuture.com"

logger = setup_logger()


class BinanceClient:
    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })

    def _sign(self, params: dict) -> dict:
        """Add timestamp and signature to request params."""
        params["timestamp"] = int(time.time() * 1000)
        query_string = "&".join([f"{k}={v}" for k, v in params.items()])
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def place_order(self, symbol: str, side: str, order_type: str,
                    quantity: float, price: float = None) -> dict:
        """
        Place a new order on Binance Futures Testnet.
        Returns the API response as a dict.
        """
        endpoint = "/fapi/v1/order"
        url = BASE_URL + endpoint

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        # Price and timeInForce are required for LIMIT orders
        if order_type == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders.")
            params["price"] = price
            params["timeInForce"] = "GTC"  # Good Till Cancelled

        # Sign the request
        params = self._sign(params)

        logger.debug(f"Sending order request | URL: {url} | Params: {params}")

        try:
            response = self.session.post(url, params=params, timeout=10)
            response_data = response.json()
            logger.debug(f"API Response | Status: {response.status_code} | Body: {response_data}")

            # Binance returns error details in JSON even on non-200 responses
            if response.status_code != 200:
                error_msg = response_data.get("msg", "Unknown API error")
                error_code = response_data.get("code", response.status_code)
                logger.error(f"API Error {error_code}: {error_msg}")
                raise Exception(f"API Error {error_code}: {error_msg}")

            return response_data

        except requests.exceptions.ConnectionError:
            logger.error("Network error: Could not connect to Binance Testnet.")
            raise Exception("Network error: Could not connect to Binance Testnet. Check your internet.")
        except requests.exceptions.Timeout:
            logger.error("Request timed out.")
            raise Exception("Request timed out. Try again.")
        except requests.exceptions.RequestException as e:
            logger.error(f"Unexpected request error: {e}")
            raise Exception(f"Unexpected request error: {e}")

from .connection_settings import ConnectionSettings
import requests


class CrossMarketDataFetcher:
    """A class to fetch market data (klines) from the Bybit API.

    Attributes:
        connection_settings (ConnectionSettings): Configuration settings containing the base URL.
        klines_limit (int): The maximum number of candlesticks (klines) to fetch per request.
    """

    def __init__(self,
        connection_settings: ConnectionSettings = ConnectionSettings(),
        klines_limit: int = 1000
    ):
        """Initializes the CrossMarketDataFetcher with connection settings and request limits.

        Args:
            connection_settings (ConnectionSettings, optional): An instance of ConnectionSettings. 
                Defaults to a new ConnectionSettings instance.
            klines_limit (int, optional): The total amount of klines to retrieve. Defaults to 1000.
        """
        self.connection_settings = connection_settings
        self.klines_limit = klines_limit

    def get_klines(self,
        symbol: str = "BTCUSDT",
        period: str = "D",
        type: str = "spot"
    ) -> list:
        """Fetches historical klines (candlestick data) for a specific symbol from Bybit.

        Args:
            symbol (str, optional): The trading pair symbol. Defaults to "BTCUSDT".
            period (str, optional): The candlestick chart interval (e.g., "D" for daily, "1" for 1m). 
                Defaults to "D".
            type (str, optional): The market category (e.g., "spot", "linear", "inverse"). 
                Defaults to "spot".

        Raises:
            ValueError: If the Bybit API returns a non-zero response code (indicating an error).

        Returns:
            list: A list of klines data if the request is successful; otherwise, an empty list.
        """
        base_url = self.connection_settings.base_url
        endpoint = "/v5/market/kline"
        full_url = f"{base_url.rstrip('/')}{endpoint}"

        params = {
            "category": type,
            "symbol": symbol,
            "interval": period,
            "limit": self.klines_limit,  # defines the total amount of klines
        }

        try:
            response = requests.get(
                full_url, params=params, timeout=10
            )
            response.raise_for_status()
            data = response.json()

            if data.get("retCode") != 0:
                raise ValueError(f"Bybit API Error: {data.get('retMsg')}")

            klines = data["result"]["list"]
            return klines
        except Exception as e:
            print(f"Error fetching data for {symbol}: {e}")
            return []  


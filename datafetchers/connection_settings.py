


class ConnectionSettings:

    DEFAULT_HEADERS = { # default headers that help to avoid cloudflare&AWS cdn blocks
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "application/json",
    } 

    API_DOMAINS_LIST = [
        # --- Mainnet domains ---
        "https://api.bybit.com",        # Main domain - Singapore(AWS)
        "https://api.bytick.com",       # Official fault tolerant mirror-domain
        
        # --- Regional mirrors ---
        "https://api.bybit-tr.com",     # Official domain for Turkey
        "https://api.bybit.nl",         # Official domain for Netherlands
        "https://api.bybit.kz",         # Official domain for Kazakhstan
        "https://api.bybitgeorgia.ge",  # Official domain for Georgia
        "https://api.spark-fintech.com",# Official domain for Hong Kong (Spark Fintech)
        "https://api.bybit.id",         # Dedicated domain for Indonesia
        "https://api.manepa.jp",        # Dedicated mirror-domain for Japan
        
        # --- Testnet & Demo ---
        "https://api-testnet.bybit.com", # Official public testnet endpoint
        "https://api-demo.bybit.com"    # General demotrading endpoint 
    ]


    def __init__(self, base_url:str=API_DOMAINS_LIST[1], headers:dict[str, str]=DEFAULT_HEADERS):
        """ This class contains a required settings to proceed almost all tools  
            ----------------------------------------------------------------------  
            That class is being used almost everywhere.
            If it is not set then the default settings will be applied  
            -----------------------------------------------------------
            base_url="https://api.bytick.com" # Official fault tolerant mirror-domain  
            DEFAULT_HEADERS = { # default headers that help to avoid cloudflare&AWS cdn blocks  
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",  
                "Accept": "application/json",  
            } 
                  """
        self.base_url = base_url
        self.headers = headers
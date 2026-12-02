from datafetchers.cross_market_datafetcher import CrossMarketDataFetcher
from datafetchers.connection_settings import ConnectionSettings

from raw_data_processor import RawDataProcessor
from train import TrainEWMA


SYMBOL="BTCUSDT"
TIMEFRAME="60" # 1 hour candles
MARKET_TYPE="linear" # perpetual futures market

TRAIN_PERIOD = 336 # train period
BURN_IN_PERIOD = 24 # burn-in period for the EWMA function. The first burn_in_period returns are used to calculate the Var_0

def main():
    cs = ConnectionSettings()
    df = CrossMarketDataFetcher(connection_settings=cs, klines_limit=TRAIN_PERIOD+BURN_IN_PERIOD) # take 2 weeks of data (336 hours) + 24 burn-in period

    klines = df.get_klines(SYMBOL, TIMEFRAME, MARKET_TYPE)

    processor = RawDataProcessor(klines)
    log_returns = processor.calculate_logarithmic_returns(klines)

    trainer = TrainEWMA(log_returns, burn_in_period=BURN_IN_PERIOD)
    trainer.plot_return_distribution() # plot the return distribution ~ N(0, 1)

    optimal_lambda = trainer.train()
    print(f"Optimal lambda: {optimal_lambda}")

if __name__ == "__main__":
    main()
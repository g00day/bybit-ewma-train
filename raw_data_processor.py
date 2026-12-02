import numpy as np



class RawDataProcessor:

    def __init__(self, klines):
        self.klines = klines

    def calculate_logarithmic_returns(self, klines):
        klines = self.klines
        returns = []

        for i in range(1, len(klines)):
            s_return = float(klines[i][4]) / float(klines[i - 1][4])
            log_return = np.log(s_return)
            returns.append(log_return)

        return returns
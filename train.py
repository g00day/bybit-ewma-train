import numpy as np
from matplotlib import pyplot as plt

from scipy.optimize import minimize_scalar


class TrainEWMA:


    def __init__(self, returns, burn_in_period=24, zero_variance=None, optimal_lam=None):
        self.returns = returns # returns list(prefered using log returns)
        self.zero_variance = zero_variance # the variance of the returns during the burn-in period. Base case for the EWMA function.
        self.burn_in_period = burn_in_period # burn in period for the EWMA function. The first burn_in_period returns are used to calculate the zero_variance.
        self.optimal_lam = optimal_lam # optimal lambda value for the EWMA function. This is calculated using the train() method.


    def plot_return_distribution(self):
        """ Plot the return distribution ~ N(0, 1) """
        plt.hist(self.returns, bins=50, density=True)

        plt.title("Return Distribution")
        plt.xlabel("Returns")
        plt.ylabel("Density")

        plt.show()


    def _calculate_zero_variance(self):
        """" Calculates the variance of the returns during the burn-in period. This is used to determine if the returns are stationary or not. If the variance is zero, it indicates that the returns are constant and not stationary.
        """
        returns = self.returns
        burn_in_period = self.burn_in_period

        burn_in_returns = returns[-burn_in_period:] # take only the burn-in period to calculate Var_0
        self.zero_variance = np.var(burn_in_returns)


    def ewma(self, lam, t_ind):
        """ Exponentially Weighted Moving Average (EWMA) function. This function calculates the EWMA of the returns using a given lambda value. The EWMA is used to smooth the returns and reduce the impact of outliers. The lambda value determines the weight given to the most recent returns, with higher values giving more weight to recent returns."""
        start_ind = len(self.returns) - self.burn_in_period # learning starts after the burn-in period

        if t_ind >= start_ind:
            # base case: if t_ind touched the candles for burn-in period then return Var_0
            return self.zero_variance
        else:
            # recursive case: calculate ewma recursively
            return lam * self.ewma(lam, t_ind + 1) + (1-lam) * (self.returns[t_ind + 1] ** 2)


    def _ewma_likelihood(self, lam):
        """ Likelihood function. expressed via a normal distribution and removing constants """
        returns = self.returns

        s = 0
        
        for t in range(len(returns) - self.burn_in_period - 1, -1, -1):
            # calculate till t hits the burn-in period
            var = self.ewma(lam, t)
            s += np.log(var) + (returns[t] ** 2) / (var)

        return s * -0.5


    def train(self):
        if self.zero_variance is None:
            self._calculate_zero_variance()

        result = minimize_scalar(
            lambda lam: -self._ewma_likelihood(lam),
            bounds=(0.01, 0.999),
            method="bounded",
        )
        self.optimal_lam = float(result.x)
        return self.optimal_lam
        
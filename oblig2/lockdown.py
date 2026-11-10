from outbreak import R_to_beta, np, plt
from datetime import date


class Beta:
    def __init__(self, filename):
        self.betas = []
        self.dates = []

        with open(filename) as f:
            lines = f.readlines()
            first_data = lines[2].split()
            first_date = self._str2date(first_data[0])

            for i in range(2, len(lines)):
                line = lines[i].split()

                current_r = float(line[2])
                current_beta = R_to_beta(current_r)
                self.betas.append(current_beta)

                current_date = self._str2date(line[0])
                delta = current_date - first_date
                self.dates.append(delta.days)


    def __call__(self, t):
        corresponding_beta = self.betas[0]
        for beta, date in zip(self.betas, self.dates):
            if t >= date:
                corresponding_beta = beta
            else:
                break

        return corresponding_beta


    def plot(self, T):
        N = 1000
        t = np.linspace(0, T, N)
        beta = np.zeros(N)
        for i in range(N):
            beta[i] = self(t[i])
        plt.plot(t, beta)
        plt.title("The time-varying beta")
        plt.xlabel("Time (days)")
        plt.ylabel("beta")
        plt.show()


    def _str2date(self, string):
        day, month, year = (int(n) for n in string.split("."))
        return date(year, month, day)


def test_Beta():
    beta_func = Beta("r_values.txt")
    expected = ((32 / 47), (5 / 47))
    computed = (beta_func(28), beta_func(29))
    tol = 1e-10
    msg = "The Beta class is not working properly"
    for exp, com in zip(expected, computed):
        assert (exp - com) < tol , msg


if __name__ == "__main__":
    from SEIR import SEIR, solve_SEIR, plot_SEIR
    test_Beta()
    beta = Beta("r_values.txt")
    beta.plot(600)
    model = SEIR(beta)
    t, u = solve_SEIR(model, T=600, N = 600,
    S_0=5.5e6, E2_0=100)
    plot_SEIR(t, u, components = ["I", "Ia"])
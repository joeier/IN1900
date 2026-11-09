from outbreak import R_to_beta
from datetime import date, timedelta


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
        print("helloo")

    def _str2date(self, string):
        day, month, year = (int(n) for n in string.split("."))
        return date(year, month, day)

test = Beta("lib/r_values.txt")
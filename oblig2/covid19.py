from SEIR import SEIR


class SEIRimport(SEIR):
    def __init__(self, sigma=0, beta=0.33, r_ia=0.1,
                r_e2=1.25, lmbda_1=0.33,
                lmbda_2=0.5, p_a=0.4, mu=0.2):

        self.sigma = sigma
        super().__init__(beta, r_ia, r_e2, lmbda_1, lmbda_2, p_a, mu)

    def __call__(self, t, u):
        equations = super().__call__(t, u)
        equations[2] += self.sigma
        return equations
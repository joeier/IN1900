from SEIR import SEIR, solve_SEIR
from lockdown import Beta


# a)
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


# b)
def test_SEIRimport():
    t = 0
    u = [1, 2, 3, 4, 5, 6]
    sigma = 10
    no_import_model = SEIR(beta=0.33)
    yes_import_model = SEIRimport(sigma=sigma, beta=0.33)
    no_import = no_import_model(t, u)
    yes_import = yes_import_model(t, u)
    msg = "The SEIRimport class is not working properly"
    for i in range(6):
        if i == 2:
            assert yes_import[i] - no_import[i] == sigma, msg
            break
        assert yes_import[i] == no_import[i], msg


# c)
if __name__ == "__main__":
    from SEIR import SEIR, solve_SEIR, plot_SEIR
    test_SEIRimport()
    beta = Beta("r_values.txt")
    beta.plot(600)
    model = SEIRimport(sigma=10, beta=beta)
    t, u = solve_SEIR(model, T=600, N = 600,
    S_0=5.5e6, E2_0=100)
    plot_SEIR(t, u, components = ["I", "Ia"])
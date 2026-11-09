from SEIR import *


# a)
def R_to_beta(R, r_ia=0.1, r_e2=1.25, lmbda_2=0.5, p_a=0.4, mu=0.2):
    return R / ((1 - p_a) * ((r_e2 / lmbda_2) + (1 / mu)) + p_a * r_ia / mu)

def test_R_to_beta():
    expected = 2.5 / 4.7
    result = R_to_beta(2.5)
    tol = 1e-10
    msg = "The R_to_beta function is not working properly"
    assert (expected - result) < tol, msg


# b)
class LockDownBeta:
    def __init__(self, t_lock, beta_0, beta_1):
        self._t_lock = t_lock
        self._beta_0 = beta_0
        self._beta_1 = beta_1

    def __call__(self, t):
        if t < self._t_lock:
            return self._beta_0
        return self._beta_1


if __name__ == "__main__":
    t_lock = 26
    beta_0 = R_to_beta(3.2)
    beta_1 = R_to_beta(0.5)
    beta_func = LockDownBeta(t_lock, beta_0, beta_1)
    model = SEIR(beta_func)
    t, u = solve_SEIR(model, 200, 400, 5.5e6, 100)
    plot_SEIR(t, u, ["I", "Ia"])


# c)
    t_lock = [19, 26, 33, 40]

    print("|-------------------------------|")
    print("| t_lock | I_peak | Ventilators |")
    print("|--------|--------|-------------|")
    for t in t_lock:
        beta_func = LockDownBeta(t, beta_0, beta_1)
        model = SEIR(beta_func)
        u = solve_SEIR(model, 200, 400, 5.5e6, 100)[1]
        I = [value[3] for value in u]
        I_peak = round(max(I))
        hospital = I_peak / 100 * 20
        ventilator = round(hospital / 100 * 25)
        print(f"| {t:6} | {I_peak:6} | {ventilator:11} |")
    print("|-------------------------------|")

# Vi ser at tidspunktet for innføringen av smittevernstiltak har stor effekt. For hver uke man venter, blir maksimumsverdien i I-kategorien mer enn tredoblet. Med en slik eksponentiell-aktig vekst, er det svært viktig å få inn tiltakene tidlig.
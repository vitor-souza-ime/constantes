import math
import matplotlib.pyplot as plt

# Defina a tolerância desejada
epsilon = 1e-6

# Valores "verdadeiros" das constantes
true_values = {
    'π': math.pi,
    'e': math.e,
    '√2': math.sqrt(2),
    'φ': (1 + math.sqrt(5)) / 2,
    'γ': 0.5772156649015329,
    'G': 0.915965594177219015054603514932384110774  # Constante de Catalan
}

# Função para calcular erro absoluto
def abs_error(vals, true_val):
    return [abs(v - true_val) for v in vals]

# -------------------- 1. π via série de Leibniz --------------------
pi_vals = []
pi_sum = 0
n = 0
while True:
    term = 4 * (-1)**n / (2*n + 1)
    pi_sum += term
    error = abs(pi_sum - true_values['π'])
    if error < epsilon:
        break
    pi_vals.append(pi_sum)
    n += 1
pi_iter = len(pi_vals)

# -------------------- 2. e via série 1/n! --------------------
e_vals = []
e_sum = 0
n = 0
fact = 1
while True:
    if n > 0:
        fact *= n
    e_sum += 1 / fact
    error = abs(e_sum - true_values['e'])
    if error < epsilon:
        break
    e_vals.append(e_sum)
    n += 1
e_iter = len(e_vals)

# -------------------- 3. √2 via Newton-Raphson --------------------
sqrt2_vals = []
x = 1.0
while True:
    x_new = 0.5 * (x + 2 / x)
    error = abs(x_new - true_values['√2'])
    if error < epsilon:
        break
    sqrt2_vals.append(x_new)
    x = x_new
sqrt2_iter = len(sqrt2_vals)

# -------------------- 4. φ via razão de Fibonacci --------------------
phi_vals = []
a, b = 1, 1
while True:
    phi_approx = b / a
    error = abs(phi_approx - true_values['φ'])
    if error < epsilon:
        break
    phi_vals.append(phi_approx)
    a, b = b, a + b
phi_iter = len(phi_vals)

# -------------------- 5. γ via série harmônica --------------------
gamma_vals = []
gamma_sum = 0
n = 1
while True:
    gamma_sum += 1/n - math.log((n+1)/n)
    error = abs(gamma_sum - true_values['γ'])
    if error < epsilon:
        break
    gamma_vals.append(gamma_sum)
    n += 1
gamma_iter = len(gamma_vals)

# -------------------- 6. G (Catalan) via série alternada de Dirichlet --------------------
G_vals = []
G_sum = 0
n = 0
while True:
    term = (-1)**n / (2*n + 1)**2
    G_sum += term
    error = abs(G_sum - true_values['G'])
    if error < epsilon:
        break
    G_vals.append(G_sum)
    n += 1
G_iter = len(G_vals)

# -------------------- Imprimindo resultados na CLI --------------------
results = {
    'π': pi_iter,
    'e': e_iter,
    '√2': sqrt2_iter,
    'φ': phi_iter,
    'γ': gamma_iter,
    'G': G_iter
}

print(f"Quantidade de iterações necessárias para convergir com ε={epsilon}:")
for const, iters in results.items():
    print(f"{const}: {iters} iterações")

# -------------------- Plotando gráficos --------------------
fig, axs = plt.subplots(3, 2, figsize=(12, 12))
axs = axs.flatten()

constants = ['π', 'e', '√2', 'φ', 'γ', 'G']
vals_list = [pi_vals, e_vals, sqrt2_vals, phi_vals, gamma_vals, G_vals]

for i, const in enumerate(constants):
    errs = abs_error(vals_list[i], true_values[const])
    axs[i].plot(range(1, len(errs)+1), errs, linewidth=2)
    axs[i].axhline(y=epsilon, color='r', linestyle='--', linewidth=1.5, label=f'ε = {epsilon}')
    axs[i].set_yscale('log')
    axs[i].set_xlabel('Iteração / Termo')
    axs[i].set_ylabel('Erro absoluto')
    axs[i].set_title(f'Convergência de {const}')
    axs[i].legend()
    axs[i].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

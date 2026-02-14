
## 📌 Descrição

Este projeto realiza uma análise comparativa da **taxa de convergência de métodos iterativos clássicos** aplicados à aproximação de constantes matemáticas fundamentais.

A motivação do estudo é avaliar quantitativamente o desempenho computacional de diferentes algoritmos numéricos, medindo o número de iterações necessárias para atingir uma precisão pré-definida (ε = 10⁻⁶) e analisando o comportamento do erro absoluto ao longo das iterações.

O programa foi desenvolvido em Python com foco didático e científico.

---

## 🔢 Constantes analisadas

O projeto implementa métodos para aproximação das seguintes constantes:

- **π** – Série de Leibniz  
- **e** – Série de Taylor  
- **√2** – Método de Newton-Raphson  
- **φ (razão áurea)** – Razões sucessivas da sequência de Fibonacci  
- **γ (constante de Euler-Mascheroni)** – Série harmônica corrigida  
- **G (constante de Catalan)** – Série de Dirichlet  

---

## 🎯 Objetivos do Projeto

- Comparar convergência linear e quadrática
- Medir o número de iterações necessárias para atingir ε = 10⁻⁶
- Visualizar o erro absoluto em escala logarítmica
- Fornecer base quantitativa para escolha de algoritmos numéricos

---

## 📊 Metodologia

O arquivo `main.py` executa os seguintes passos:

1. Define uma tolerância ε = 10⁻⁶.
2. Executa cada método iterativo.
3. Calcula o erro absoluto a cada iteração.
4. Interrompe quando erro ≤ ε.
5. Registra o número total de iterações.
6. Plota gráficos do erro em escala logarítmica.
7. Imprime no terminal:
   - Nome da constante
   - Método utilizado
   - Número de iterações necessárias para convergência

---

## 📈 Interpretação dos Resultados

- Métodos de **convergência quadrática** (ex: Newton-Raphson) apresentam queda acentuada do erro.
- Métodos de **convergência linear** (ex: série de Leibniz) apresentam redução lenta e aproximadamente linear em escala logarítmica.
- Séries com termos fatoriais (ex: Taylor para e) convergem rapidamente.
- Séries harmônicas apresentam convergência lenta devido à natureza logarítmica do erro.

---

## ▶️ Como Executar

### 1️⃣ Clonar o repositório

```bash
git clone https://github.com/vitor-souza-ime/constantes.git
cd constantes
````

### 2️⃣ Instalar dependências

Requer Python 3.8 ou superior.

```bash
pip install numpy matplotlib
```

### 3️⃣ Executar o programa

```bash
python main.py
```

---

## 🖥️ Saída Esperada

No terminal:

```
Constante: π
Método: Série de Leibniz
Iterações: XXXXX

Constante: e
Método: Série de Taylor
Iterações: XXXXX
...
```

Na interface gráfica:

* Gráficos individuais do erro absoluto por iteração
* Escala logarítmica no eixo do erro
* Visualização clara das diferenças entre taxas de convergência

---

## 🧠 Fundamentação Teórica

A taxa de convergência descreve o comportamento assintótico do erro de um método iterativo.

Classificação:

* Convergência linear
* Convergência quadrática
* Convergência de ordem superior

Métodos de ordem superior reduzem o erro significativamente mais rápido, impactando diretamente o custo computacional.

---

## 📚 Referências Bibliográficas

* BURDEN, R.; FAIRES, J. *Numerical Analysis*.
* PRESS, W. et al. *Numerical Recipes*.
* HIGHAM, N. *Accuracy and Stability of Numerical Algorithms*.
* MAOR, E. *e: The Story of a Number*.
* HAVIL, J. *Gamma: Exploring Euler’s Constant*.
* LIVIO, M. *The Golden Ratio*.

---

## 📌 Aplicações

* Computação científica
* Análise de eficiência algorítmica
* Ensino de métodos numéricos
* Validação de bibliotecas matemáticas
* Estudos de precisão em ponto flutuante

---

## 📄 Licença

Este projeto é destinado a fins acadêmicos e educacionais.

```
```

# BILA: Benefício Interseccional Líquido Ajustado / Benefit Intersectional Adjusted Net Optimization (BIANO)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/release/python-3110/)

---

## 🇧🇷 Português

### Descrição
O **BILA (Benefício Interseccional Líquido Ajustado)** é uma métrica de *fairness* (equidade) projetada especificamente para o contexto da saúde pública. Diferente de métricas estatísticas tradicionais, o BILA foca na **utilidade clínica real** e na **interseccionalidade**, permitindo avaliar como algoritmos de Machine Learning impactam diferentes subgrupos populacionais (ex: raça, gênero, idade e classe social combinados).

Esta métrica é particularmente relevante para países com alta heterogeneidade, como o Brasil, onde a equidade é um princípio fundamental do Sistema Único de Saúde (SUS).

### Funcionalidades
- **Cálculo do BILA Score:** Uma métrica de 0 a 1 que resume a equidade do modelo.
- **Análise Interseccional:** Estratificação automática de subgrupos complexos.
- **Visualização de Disparidades:** Gráficos prontos para identificar quais grupos estão sendo subatendidos.
- **Ajuste de Custo-Benefício:** Permite calibrar a métrica de acordo com a gravidade clínica de falsos positivos vs. falsos negativos.

---

## 🇺🇸 English

### Description
**Benefit Intersectional Adjusted Net Optimization (BIANO)** is a fairness metric specifically designed for the public health context. Unlike traditional statistical metrics, BIANO focuses on **real-world clinical utility** and **intersectionality**, allowing for the evaluation of how Machine Learning algorithms impact different population subgroups (e.g., race, gender, age, and social class combined).

This metric is particularly relevant for highly heterogeneous countries like Brazil, where equity is a fundamental principle of the Unified Health System (SUS).

### Features
- **BIANO Score Calculation:** A 0 to 1 metric summarizing model equity.
- **Intersectional Analysis:** Automatic stratification of complex subgroups.
- **Disparity Visualization:** Ready-to-use charts to identify underserved groups.
- **Cost-Benefit Adjustment:** Allows calibration based on the clinical severity of false positives vs. false negatives.

---

## 🚀 Instalação / Installation

```bash
git clone https://github.com/fabianofilho/bila-equidade.git
cd bila-equidade
pip install -r requirements.txt
```

## 📊 Exemplo de Uso / Usage Example

```python
from bila.bila_calculator import calculate_biano, plot_biano_subgroups

# Calcule o score / Calculate the score
biano_score, subgroup_nbs = calculate_biano(
    y_true=y_test,
    y_pred_proba=y_pred_proba,
    sensitive_features_df=sensitive_features,
    cost_benefit_ratio=0.25
)

# Visualize as disparidades / Visualize disparities
plot_biano_subgroups(subgroup_nbs)
```

## 📄 Licença / License
Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para detalhes. / This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

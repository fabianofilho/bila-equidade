# BILA: Intersectional Adjusted Net Benefit

This repository contains the implementation of the **Intersectional Adjusted Net Benefit (BILA)** metric, a tool developed to evaluate fairness in Machine Learning (ML) models applied to healthcare, focusing on the analysis of intersectional subgroups and clinical net benefit.

Inspired by the simplicity and modularity of projects like `pmcboost`, this project aims to provide a practical solution for researchers and developers seeking to integrate fairness evaluation into their ML pipelines, especially in the context of public health where population heterogeneity demands more granular approaches to ensure equity.

## Features

*   **BILA Calculation:** Implementation of the BILA metric to quantify the fairness of predictive models.
*   **Intersectional Analysis:** Support for fairness evaluation in subgroups defined by the combination of multiple sensitive attributes.
*   **Clinical Net Benefit:** Incorporation of the net benefit concept to align fairness evaluation with real clinical outcomes.
*   **Visualizations:** Tools to visualize BILA results and identify disparities.
*   **Practical Examples:** Demonstrations of BILA usage in healthcare datasets.

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/bila-repo.git
cd bila-repo
```

Create and activate a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venc\Scripts\activate # Windows
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

A detailed example of how to use the BILA metric in an ML pipeline can be found in the `examples/` folder.

## Contribution

Contributions are welcome! Feel free to open issues or pull requests.

## License

This project is licensed under the MIT License. See the `LICENSE` file for more details.

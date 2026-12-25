# Growth-Analytics-1
# E-commerce Funnel Analysis

## Overview

This project analyzes customer behavior in an e-commerce store to identify where shoppers drop off between viewing products, adding them to their carts, and completing purchases.

The objective is to investigate conversion bottlenecks, compare customer behavior across product categories and brands, and propose a data-driven growth experiment.

The analysis follows the **OHEC framework: Observation, Hypo**esis, Evidence, and **conclusion**.

## Dataset

**Source:** [eCommerce Behavior Data from Multi-Category Store](https://www.kaggle.com/datasets/mkechinov/ecommerce-behavior-data-from-multi-category-store)

**Period:** October 2019

The dataset contains customer interactions, including:

- Product views
- Cart additions
- Purchases
- Product categories
- Brands
- Prices

Approximately 1% of users were selected for analysis, retaining their recorded events.

The dataset is not included in this repository due to its size.

## Tools Used

- Python
- pandas
- matplotlib
- Visual Studio Code

## Project Structure

```text
ecommerce-funnel/
├── data/                 # Dataset (not uploaded)
├── src/
│   ├── load.py
│   └── analyze.py
├── reports/
│   ├── funnel.png
│   └── report.md
├── README.md
└── requirements.txt
```

## How to Run

### 1. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Download the dataset

Download the October 2019 CSV file from Kaggle.

Place it inside the `data/` folder as:

`data/2019-Oct.csv`

### 3. Generate the sample

```bash
python src/load.py
```

This creates `data/sample.csv`.

### 4. Run the analysis

```bash
python src/analyze.py
```

The script generates funnel statistics, category comparisons, price-band comparisons, brand comparisons, and a funnel visualization.

## Key Findings

### Overall Funnel

| Stage | User-Product Pairs |
|---|---:|
| View | 231,776 |
| Cart | 5,042 |
| Purchase | 2,559 |

**Conversion rates:**

- View-to-cart: 2.18%
- Cart-to-purchase: 50.75%
- View-to-purchase: 1.10%

The largest drop-off occurs between product views and cart additions.

### Brand Comparison

Brand-level analysis revealed differences in conversion behavior.

| Brand | View-to-Cart | Cart-to-Purchase |
|---|---:|---:|
| Samsung | 6.3% | 57.3% |
| Apple | 5.3% | 50.7% |
| Xiaomi | 3.7% | 42.1% |
| Huawei | 4.4% | 58.4% |
| Oppo | 4.9% | 68.0% |

Samsung and Apple demonstrated relatively high view-to-cart conversion rates.

Oppo recorded a higher cart-to-purchase conversion rate than either brand.

These differences suggest that customer behavior varies across brands, although the dataset cannot establish the underlying causes.

## Funnel Visualization

![E-commerce Funnel](reports/funnel.png)

## Growth Marketing Analysis

The project explores the hypothesis that brand familiarity, customer trust, and perceived product value may influence purchasing behavior.

While brand-level conversion differences were observed, the dataset does not directly measure customer trust or product preferences.

Therefore, the hypothesis remains inconclusive.

A proposed next step is an A/B test examining whether clearer product-feature information improves view-to-cart conversion.

For the complete OHEC analysis, see [the report](reports/report.md).

## Limitations

- The funnel counts user-product pairs rather than unique customers.
- Purchases without recorded cart additions are excluded.
- Event chronology is not verified.
- The analysis covers only October 2019.
- Missing product information may affect comparisons.
- Observational data cannot establish causation.

## AI Assistance

AI tools assisted with the initial Python implementation and the formal presentation of the written report.

The code was reviewed and understood, while the marketing observations, hypothesis, and interpretation were developed through independent analysis.

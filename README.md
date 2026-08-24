# UK Train Rides | Passenger & Service Intelligence

> A focused exploratory analysis of **31,653 UK railway journeys**, turning transaction records into practical signals about passenger behavior, pricing, demand, and service reliability.

[![Notebook](https://img.shields.io/badge/analysis-Jupyter%20Notebook-F37626?logo=jupyter&logoColor=white)](EDA.ipynb)
[![Report](https://img.shields.io/badge/report-PDF-B3261E?logo=adobeacrobatreader&logoColor=white)](analysis_report.pdf)
[![Data](https://img.shields.io/badge/data-CSV-2E7D32)](railway.csv)

## The story in one view

```mermaid
flowchart LR
	A[Passenger journeys] --> B[Purchase behavior]
	A --> C[Pricing & ticket class]
	A --> D[Station demand]
	A --> E[Journey outcomes]
	B --> F[Digital adoption]
	C --> G[Value visibility]
	D --> H[Resource planning]
	E --> I[Reliability action]
```

## Headline signals

| Signal | What it suggests |
| --- | --- |
| **58.5% online purchases** | Digital adoption is strong, creating room for better personalization and retention. |
| **82.6% without a railcard** | Many passengers may be missing a visible savings or loyalty opportunity. |
| **7.2% delayed journeys** | Reliability remains a material part of the customer experience. |
| **0.8% cancelled journeys** | Cancellation volume is smaller, but high-impact when it occurs. |
| **£43.37 average fare** | Pricing transparency matters across value-sensitive customer segments. |

## What this project investigates

### Passenger behavior
How customers purchase tickets, which channels they use, and how railcard adoption varies across the journey base.

### Revenue and value
How fares are distributed, where standard and first-class demand sit, and where clearer value communication could improve decisions.

### Network pressure
Which departure stations carry the greatest volume and where staffing, crowd management, and planning deserve attention.

### Service performance
How often journeys are delayed or cancelled and which recorded delay reasons deserve operational focus.

## Repository map

| File | Purpose |
| --- | --- |
| [`EDA.ipynb`](EDA.ipynb) | Full exploratory analysis with data preparation, calculations, and visual investigation. |
| [`railway.csv`](railway.csv) | Source railway journey records. |
| [`railway_data_dictionary.csv`](railway_data_dictionary.csv) | Definitions for the dataset fields. |
| [`analysis_report.pdf`](analysis_report.pdf) | Professional report containing the findings and recommendations. |

## Key recommendations

1. Surface railcard savings and cheaper alternatives clearly during digital checkout.
2. Prioritize maintenance and disruption planning on the routes driving the greatest reliability impact.
3. Align station staffing and customer communication with concentrated demand periods.
4. Use purchase behavior to create more relevant repeat-journey and loyalty offers.
5. Make fares easier to compare so customers can choose with confidence.

## Explore the work

- Start with the [`analysis report`](analysis_report.pdf) for the executive narrative.
- Open the [`EDA notebook`](EDA.ipynb) to inspect the analysis interactively.
- Review the [`data dictionary`](railway_data_dictionary.csv) before working directly with the source data.

## Method note

The project is descriptive exploratory analysis. Findings identify patterns in the supplied journey records; they should be validated against operational systems before being used for forecasting, investment decisions, or causal claims.

# UK Train Rides Analysis

Exploratory data analysis of UK railway journeys, covering passenger purchasing behavior, ticket pricing, railcard usage, station demand, delays, and cancellations.

## Contents

- `EDa.ipynb`: notebook-based exploratory analysis
- `railway.csv`: railway journey dataset
- `railway_data_dictionary.csv`: field definitions
- `enhanced_railway_pdf.py`: report generation script
- `UK_Train_Rides_Insights_Enhanced.pdf`: polished analysis report
- `report_images/`: charts used in the report

## Generate the report

Create or activate a Python virtual environment, install the dependencies, and run:

```powershell
python -m pip install pandas matplotlib seaborn reportlab
python enhanced_railway_pdf.py
```

The generated report is saved as `UK_Train_Rides_Insights_Enhanced.pdf`.

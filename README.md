Data Analytics with Python

Major Project: Titanic Data Cleaning, Analysis, Visualization and Flask REST API

1. Project Overview

This project performs end-to-end data analytics on the Titanic dataset.

The project covers the complete data analytics lifecycle, including data acquisition, data cleaning, data quality validation, feature engineering, exploratory data analysis, statistical analysis, data visualization and REST API development.

It also includes an interactive Power BI dashboard for exploring passenger survival patterns and demographic characteristics.

The project includes:

- Data acquisition
- Data cleaning
- Data quality validation
- Feature engineering
- Exploratory Data Analysis (EDA)
- Statistical analysis
- Data visualization
- Flask REST API development
- API testing using Postman
- Automated unit testing
- API pagination
- Downloadable CSV responses
- Interactive Power BI dashboard

---

2. Technologies Used

Programming and Data Analysis

- Python 3
- Pandas
- NumPy
- Seaborn
- Matplotlib

API Development and Testing

- Flask
- Postman
- Automated Unit Testing

Business Intelligence and Visualization

- Microsoft Power BI

Development Tools

- Jupyter Notebook
- PyCharm
- Git and GitHub

---

3. Project Structure

The project is organized into separate modules and folders to maintain a clear and reusable project structure.

data-analytics-major-project/
│
├── app.py
├── preprocessing.py
├── analysis.py
├── visualization.py
├── requirements.txt
├── README.md
│
├── data/
│   └── cleaned_titanic.csv
│
├── outputs/
│   ├── survival_count.png
│   ├── survival_by_sex.png
│   ├── survival_by_class.png
│   ├── age_distribution.png
│   ├── fare_by_class.png
│   ├── family_size_survival.png
│   └── correlation_heatmap.png
│
├── notebooks/
│   └── titanic_analysis.ipynb
│
├── postman/
│   └── Titanic_Analytics.postman_collection.json
│
├── powerbi/
│   └── Titanic_Analytics_Dashboard.pbix
│
└── screenshots/
    └── dashboard/
        ├── 01_Survival_Overview.png
        └── 02_Passenger_Fare_Analysis.png

File and Folder Description

File / Folder| Description
app.py| Flask application containing REST API endpoints
preprocessing.py| Handles data loading, cleaning, feature engineering and validation
analysis.py| Performs analytical calculations and generates insights
visualization.py| Creates and saves statistical visualizations
requirements.txt| Contains Python project dependencies
README.md| Project documentation
data/| Stores the cleaned Titanic dataset
outputs/| Stores generated Python visualization images
notebooks/| Contains the Jupyter Notebook used for exploratory analysis
postman/| Contains the Postman API testing collection
powerbi/| Stores the Power BI dashboard file
screenshots/| Stores project screenshots for documentation and presentation

Generated Project Outputs

- cleaned_titanic.csv — Cleaned and feature-engineered dataset.
- survival_count.png — Passenger survival count visualization.
- survival_by_sex.png — Survival rate by sex.
- survival_by_class.png — Survival by passenger class and sex.
- age_distribution.png — Age distribution by survival.
- fare_by_class.png — Fare distribution by class and survival.
- family_size_survival.png — Relationship between family size and survival.
- correlation_heatmap.png — Correlation analysis of numerical variables.
- Titanic_Analytics.postman_collection.json — Postman collection used for API testing.
- Titanic_Analytics_Dashboard.pbix — Interactive Power BI report.

---

4. Dataset

The Titanic dataset is loaded from the official Seaborn GitHub repository:

https://raw.githubusercontent.com/mwaskom/seaborn-data/refs/heads/master/titanic.csv

The dataset contains information about passengers, including:

- Survival
- Passenger class
- Sex
- Age
- Number of siblings/spouses
- Number of parents/children
- Fare
- Embarkation
- Deck

---

5. Data Cleaning

The following cleaning operations are performed:

1. Standardize column names.
2. Remove duplicate rows.
3. Convert numeric columns safely.
4. Fill missing age values using the median based on passenger class and sex.
5. Fill missing embarkation values using the mode.
6. Replace missing deck values with Unknown.
7. Replace non-positive fares with the median fare of the corresponding passenger class.
8. Remove redundant alive and class columns.
9. Create analytical features.
10. Save the cleaned dataset as cleaned_titanic.csv.

---

6. Feature Engineering

The following features are created:

- family_size
- is_alone
- age_band
- fare_band
- passenger_category

Passenger Category

Passengers are categorized using age and sex:

- Child Male
- Child Female
- Adult Male
- Adult Female

---

7. Data Validation

The cleaned dataset is validated for:

- Required columns
- Duplicate rows
- Valid survival values
- Valid passenger classes
- Valid age range
- Positive fare values
- Missing critical values

---

8. Data Analysis

The project analyzes:

- Overall survival rate
- Survival by sex
- Survival by passenger class
- Survival by age group
- Survival by family size
- Fare distribution
- Correlation between numerical variables

---

9. Python Data Visualizations

The project generates the following charts:

1. Passenger Survival Count
2. Survival Rate by Sex
3. Survival by Passenger Class and Sex
4. Age Distribution by Survival
5. Fare by Class and Survival
6. Family Size and Survival
7. Correlation Heatmap

All charts are saved inside the outputs folder.

---

10. Flask REST API

The Flask application provides REST API endpoints for accessing passenger information and analytical results.

Health Check

GET /api/health

Summary

GET /api/summary

Insights

GET /api/insights

Passenger Data

GET /api/passengers

Passenger data can be filtered using query parameters:

GET /api/passengers?sex=female&pclass=1&survived=1&limit=10

API Enhancements

The API has been extended with the following features:

- Pagination for passenger records.
- Downloadable CSV responses.
- Automated unit testing.
- API endpoint validation using Postman.

These features improve API usability, data accessibility and testing reliability.

---

11. Power BI Interactive Dashboard

An interactive Power BI dashboard has been developed to present the analytical findings in a business-friendly format.

The dashboard is organized into two report pages.

Page 1: Survival Overview

This page focuses on overall passenger survival and the differences in survival outcomes across passenger groups.

Key Performance Indicators (KPIs):

- Total Passengers
- Survived Passengers
- Non-Survived Passengers
- Overall Survival Rate

Visualizations:

- Passenger Survival Distribution
- Survival Rate by Gender
- Survival Rate by Passenger Class
- Survival Rate by Age Group

Narrative:

Key Survival Insights summarizes the overall survival rate and the differences in survival outcomes between male and female passengers.

Page 2: Passenger & Fare Analysis

This page focuses on passenger demographics, family status and ticket fare patterns.

Key Performance Indicators:

- Average Passenger Age
- Average Ticket Fare
- Male Survivors
- Female Survivors

Planned analytical visualizations:

- Survival Rate by Passenger Category
- Passenger Travel Status Distribution
- Age vs Fare Analysis by Survival Status
- Passenger Class and Gender Analysis
- Survival Rate Decomposition
- Factors Associated with Passenger Survival

Dashboard File

The editable Power BI report is stored in:

powerbi/Titanic_Analytics_Dashboard.pbix

Dashboard screenshots are stored in:

screenshots/dashboard/

---

12. Expected Findings and Interpretation

The analysis of the cleaned dataset provides the following observations.

Overall Survival

The overall survival rate calculated by the project is approximately 41.49%.

Subgroup survival rates should be compared with the overall rate rather than relying only on passenger counts.

Survival by Sex

The analysis shows a substantial difference in survival rates between male and female passengers.

- Female survival rate: approximately 73.97%
- Male survival rate: approximately 21.90%

These values describe an association in the historical dataset and should not be interpreted as evidence of causation.

Survival by Passenger Class

Survival rates also vary across passenger classes:

- First class: approximately 63.68%
- Second class: approximately 50.91%
- Third class: approximately 25.81%

Sex and passenger class should be considered together to avoid oversimplifying the survival patterns.

Age Analysis

Age-band analysis is used to examine survival across different life stages.

The project uses the following age bands:

- Child
- Teen
- Young Adult
- Adult
- Senior

The age distribution is also visualized using a histogram with survival information.

Fare Analysis

Fare is a skewed numerical feature. Therefore, the project uses a box plot in its Python analysis to examine fare distributions across passenger classes and survival groups rather than relying only on average fare values.

Family Size Analysis

The project creates family_size and is_alone features to examine whether family size is associated with survival outcomes.

The analysis compares solo passengers with passengers travelling in different family-size groups.

Correlation Analysis

A correlation heatmap is used as a screening tool to identify numerical relationships between variables.

Correlation does not establish causality.

«Note: Numerical findings are generated from the cleaned dataset at runtime. They may change if the source dataset or data-cleaning rules are updated.»

---

13. Limitations

The project has the following limitations:

- The Titanic dataset is historical and observational; the results show associations rather than causal relationships.
- Age imputation reduces missing values but introduces estimated values.
- The deck column is highly incomplete, so conclusions based on deck should be treated as exploratory.
- Several dataset columns contain overlapping information and must be handled carefully to avoid data leakage.
- The Flask API is implemented as a learning project. A production deployment would require authentication, logging, rate limiting and a production WSGI server.
- The Power BI dashboard is based on the cleaned dataset and its analytical assumptions.

---

14. Conclusion

This project demonstrates the complete data analytics lifecycle, starting from source-data acquisition and continuing through data profiling, cleaning, validation, feature engineering, descriptive analysis, statistical analysis and visualization.

The project also demonstrates how analytical results can be delivered through a Flask REST API, tested using Postman and automated unit tests, and explored through an interactive Power BI dashboard.

Additional API features, including pagination and downloadable CSV responses, improve the accessibility and usability of the application.

The workflow is reproducible because data transformations and analytical operations are implemented using Python, Pandas and related libraries.

Overall, the project demonstrates practical skills in data analytics, data processing, visualization, API development, testing and business intelligence.

---

15. Future Scope

The project can be extended in the following ways:

- Containerize the Flask application using Docker.
- Deploy the API to a cloud platform with monitoring and secured configuration.
- Add authentication, rate limiting and production-grade logging.
- Improve dashboard interactivity with additional analytical views.
- Build and evaluate a separate predictive model while excluding leakage-prone fields.

Automated unit testing, API pagination and downloadable CSV responses have already been implemented.

---

16. Submission Checklist

- [x] Source code runs without errors.
- [x] Jupyter Notebook runs without errors.
- [x] Cleaned CSV is generated.
- [x] All required Python chart images are generated.
- [x] README explains project setup, commands, endpoint examples and assumptions.
- [x] Postman collection contains API tests.
- [x] Automated unit tests implemented.
- [x] API pagination implemented.
- [x] Downloadable CSV responses implemented.
- [x] Power BI report pages created.
- [x] Key Survival Insights narrative added.
- [x] Final Power BI visuals, tooltips and navigation validated.
- [x] Dashboard screenshots added to the screenshots folder.
- [x] Project report updated with dashboard screenshots.
- [x] PBIX file saved in the powerbi folder.
- [x] Virtual environments, caches and secrets excluded from the repository.
- [x] Final project files committed and pushed to GitHub.
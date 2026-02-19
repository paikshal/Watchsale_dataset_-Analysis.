from docx import Document
from docx.shared import Inches

try:
    document = Document()

    document.add_heading('Comprehensive Smartwatch Propensity Analysis Report', 0)

    # 1. Business Objective
    document.add_heading('1. Business Objective', level=1)
    document.add_paragraph('To optimize marketing ROI by identifying high-propensity customers for the new smartwatch launch. We aim to minimize contact costs ($1.8) while maximizing profit ($112) per targeted customer.')

    # 2. Data Problems & Fixes
    document.add_heading('2. Specific Case Inquiry: Data Problems', level=1)
    document.add_paragraph('We identified and resolved the following issues:')
    document.add_paragraph('Duplicates: 3,592 duplicate customer IDs were removed.', style='List Bullet')
    document.add_paragraph('Missing Values: Found in Gender, Age, Income, etc. Imputed using Median (for numbers) and Mode (for categories).', style='List Bullet')

    # 3. Visual Explorations
    document.add_heading('3. Specific Case Inquiry: Visual Insights', level=1)
    document.add_paragraph('Age: Buyers are significantly younger (Avg: 31) than non-buyers (Avg: 41).', style='List Bullet')
    document.add_paragraph('Gender: Males (23%) are 3x more likely to buy than Females (7%).', style='List Bullet')
    document.add_paragraph('Region: Midlands & North show the highest propensity.', style='List Bullet')

    # 4. Model Selection (Updated)
    document.add_heading('4. Specific Case Inquiry: Modeling Technique', level=1)
    document.add_paragraph('We compared Logistic Regression, Random Forest, and Gradient Boosting.')
    document.add_paragraph('Champion Model: Gradient Boosting', style='List Bullet')
    document.add_paragraph('Why? It achieved the highest Accuracy (87%) and significantly better Recall (44%) than Logistic Regression (24%) and Random Forest (12%).', style='List Bullet')
    document.add_paragraph('It captures almost 2x more buyers than the other models.', style='List Bullet')

    # 5. Metrics
    document.add_heading('5. Specific Case Inquiry: Metrics & Evaluation', level=1)
    document.add_paragraph('We used ROC-AUC and Recall as key metrics.')
    document.add_paragraph('Accuracy: ~87%', style='List Bullet')
    document.add_paragraph('Recall (Buyers Detected): 44% (Best among all models)', style='List Bullet')
    document.add_paragraph('Lift Analysis: Targeting top 20% customers captures significant portion of actual buyers.', style='List Bullet')

    # 6. ROI Estimation
    document.add_heading('6. Specific Case Inquiry: ROI Estimate', level=1)
    document.add_paragraph('Based on Cost ($1.8) and Profit ($112):')
    document.add_paragraph('Optimal Strategy: Target Top 50-60% of customers ranked by Gradient Boosting probability.', style='List Bullet')
    document.add_paragraph('Result: Maximizes total profit while avoiding the bottom 40% who yield negative ROI.', style='List Bullet')

    document.save('Comprehensive_Analysis_Report.docx')
    print("Comprehensive report generated successfully.")

except ImportError:
    print("Error: python-docx library not installed.")
except Exception as e:
    print(f"Error generating report: {e}")

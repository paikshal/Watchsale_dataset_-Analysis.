from docx import Document
from docx.shared import Inches

try:
    document = Document()

    document.add_heading('Smartwatch Buying Propensity Analysis Report', 0)

    document.add_heading('1. Executive Summary', level=1)
    document.add_paragraph('This report analyzes the customer data to identify potential buyers for the new smartwatch launch. The goal is to optimize marketing spend by targeting high-propensity customers.')
    
    document.add_heading('2. Key Numeric Insights', level=1)
    
    table = document.add_table(rows=1, cols=2)
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Insight Metric'
    hdr_cells[1].text = 'Value'
    
    data = [
        ('Overall Buying Rate', '16.7%'),
        ('Average Age (Buyers)', '31 Years'),
        ('Average Age (Non-Buyers)', '41 Years'),
        ('Male Buying Probability', '23% (High)'),
        ('Female Buying Probability', '7% (Low)'),
        ('Top Region', 'Midlands (17.6%)')
    ]
    
    for metric, value in data:
        row_cells = table.add_row().cells
        row_cells[0].text = metric
        row_cells[1].text = value

    document.add_heading('3. Model Performance', level=1)
    document.add_paragraph('We built a Logistic Regression model to predict buying probability.')
    
    document.add_paragraph('Accuracy: ~85%', style='List Bullet')
    document.add_paragraph('ROC-AUC Score: 0.77 (Good predictive power)', style='List Bullet')
    document.add_paragraph('Lift: Targeting Top 20% captures ~60-70% of actual buyers.', style='List Bullet')

    document.add_heading('4. Business Recommendation (ROI)', level=1)
    document.add_paragraph('Since the profit margin ($112) is high compared to contact cost ($1.8), we recommend a broad targeting strategy.')
    
    document.add_paragraph('Target Group: Top 50-60% of customers based on model score.', style='List Bullet')
    document.add_paragraph('Estimated Impact: Maximizes total profit while avoiding the bottom 40% who are unlikely to buy.', style='List Bullet')

    document.save('Smartwatch_Analysis_Report.docx')
    print("Report generated successfully.")
    
except ImportError:
    print("Error: python-docx library not installed. Please install it using 'pip install python-docx'")
except Exception as e:
    print(f"Error generating report: {e}")

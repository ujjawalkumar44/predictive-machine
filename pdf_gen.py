import os
try:
    from fpdf import FPDF
except ImportError:
    print("fpdf2 not installed")
    exit(1)

class PDF(FPDF):
    def header(self):
        self.set_font('helvetica', 'B', 15)
        self.cell(0, 10, 'Predictive Maintenance System - Machine Learning Overview', 0, 1, 'C')
        self.ln(5)

    def chapter_title(self, title):
        self.set_font('helvetica', 'B', 12)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 8, title, 0, 1, 'L', 1)
        self.ln(2)

    def chapter_body(self, body):
        self.set_font('helvetica', '', 11)
        self.multi_cell(0, 6, body)
        self.ln(5)

    def chapter_code(self, code):
        self.set_font('courier', '', 9)
        self.set_fill_color(240, 240, 240)
        self.multi_cell(0, 5, code, 0, 'L', 1)
        self.ln(5)

pdf = PDF()
pdf.add_page()

sections = [
    ("1. Overview & Objective", 
     "This document outlines the Machine Learning (ML) architecture implemented within the Predictive Maintenance System. It is designed to provide management and stakeholders with a clear understanding of how the system predicts potential machine breakdowns.\n\n"
     "The primary goal of the ML model is to predict the probability of a machine breaking down before it actually happens. By identifying high-risk machines early, maintenance teams can take proactive measures, reducing unplanned downtime and saving costs."),
    
    ("2. What We Have Used (The Algorithm)",
     "The system utilizes a Random Forest Classifier.\n\n"
     "- What it is: Random Forest is an advanced ensemble learning algorithm that creates multiple 'decision trees' (in our system, 100 distinct trees). Each tree analyzes the historical machine data independently and makes a prediction. The final outcome is determined by a majority vote across all trees.\n"
     "- Why we chose it: It is highly accurate, robust against overfitting, and can handle complex interactions between different machine metrics without requiring extensive manual tuning."),
    
    ("3. How Predictions Work Across Different Machines",
     "A key strength of our predictive system is its ability to evaluate different types of machinery - ranging from heavy earthmovers to smaller auxiliary pumps - using a unified approach.\n\n"
     "The model does not simply memorize machine names; instead, it analyzes universal health indicators. The key metrics fed into the model include:\n"
     "- Total Running Hrs: The overall operational time of the equipment.\n"
     "- Progressive Work vs Breakdown Hrs: The ratio of how long a machine has worked versus how long it has been in a broken state.\n"
     "- Progressive Maintenance Hrs: The total hours spent on maintaining the machine.\n"
     "- Availability & Utilization %: Metrics indicating how often the machine was available for use and how intensively it was used.\n"
     "- Life Completed (in Yrs): The overall age of the equipment.\n\n"
     "How It Adapts to Different Machines:\n"
     "Because different machines have vastly different operational profiles, the Random Forest algorithm looks at the *relationships* between these metrics rather than absolute numbers. For example, a 10% drop in 'Availability' combined with a slight increase in 'Maintenance Hrs' might be a critical red flag for older equipment, but completely normal for newer ones. The model learns these nuanced, multi-dimensional patterns across the entire fleet. This allows it to provide highly tailored Breakdown Probabilities for any machine type without needing a separate algorithm for each one."),
    
    ("4. The End-to-End ML Pipeline",
     "1. Training Phase: The model ingests the historical dataset. It performs an 80/20 train-test split, meaning 80% of the data is used to learn patterns and 20% is used to validate its accuracy.\n"
     "2. Prediction Phase: Once deployed in the dashboard, the model evaluates real-time metrics of each machine and outputs a Breakdown Probability %.\n"
     "3. Actionable Insights: Machines with a high breakdown probability are clearly displayed and prioritized in the system, directing staff to inspect them immediately."),
    
    ("5. Business Impact",
     "- Shift from Reactive to Predictive: We no longer wait for a machine to fail to service it.\n"
     "- Resource Optimization: Maintenance personnel are directed to machines that actually need attention.\n"
     "- Reduced Downtime: Early intervention prevents catastrophic failures, saving both time and financial resources.")
]

for title, body in sections:
    pdf.chapter_title(title)
    pdf.chapter_body(body)

pdf.add_page()
pdf.chapter_title("6. Code Implementation & Practical Example")
pdf.chapter_body("Below is the core Python snippet used in our dashboard (app.py) to generate live predictions. It loads the pre-trained Random Forest model and processes the machine data:")

code_snippet = """# 1. Load the trained Random Forest model
model = joblib.load("models/maintenance_model.pkl")

# 2. Extract the exact 7 health features the model requires
features = [
    'Progressive Work Hours', 'Progressive Breakdown Hrs',
    'Progressive Maintenance Hrs', 'Actual Progressive % Availability',
    'Actual Progressive % Utilization', 'Total Running Hrs.',
    'Life Completed (in Yrs)'
]
X = df[features]

# 3. Predict Breakdown Probability (Class 1 = BREAKDOWN)
probs = model.predict_proba(X)[:, 1]
df['Breakdown Probability %'] = np.round(np.array(probs) * 100, 2)
"""
pdf.chapter_code(code_snippet)

example_text = (
    "Practical Prediction Example:\n\n"
    "Imagine we pass the following live data for 'Machine X' into the code above:\n"
    " - Work Hours: 1200\n"
    " - Breakdown Hrs: 150\n"
    " - Maintenance Hrs: 50\n"
    " - Availability: 85%\n"
    " - Utilization: 80%\n"
    " - Total Running: 5000\n"
    " - Life Completed: 12 Years\n\n"
    "The code passes these 7 numbers into the Random Forest model. The 100 decision trees instantly analyze this specific combination based on historical patterns.\n\n"
    "If 78 out of the 100 trees conclude that machines with a similar pattern historically broke down, the code outputs: Breakdown Probability = 78.0%. "
    "Because this exceeds our safety threshold, Machine X is immediately flagged as HIGH RISK on the dashboard, prompting immediate inspection."
)
pdf.chapter_body(example_text)

pdf.add_page()
pdf.chapter_title("7. Complete Model Training Code (maintenance_model.pkl)")
pdf.chapter_body("The 'maintenance_model.pkl' file is a binary file containing the trained Random Forest. Below is the complete Python source code (train_model.py) used to clean the data, train the model, and generate that .pkl file:")

try:
    with open("c:\\Users\\KIIT0001\\Desktop\\CCL FINAL\\train_model.py", "r", encoding="utf-8") as f:
        train_model_code = f.read()
    pdf.set_font('courier', '', 8)
    pdf.set_fill_color(240, 240, 240)
    pdf.multi_cell(0, 4, train_model_code, 0, 'L', 1)
    pdf.ln(5)
except Exception as e:
    pdf.chapter_body(f"[Error loading train_model.py: {e}]")

pdf_path = os.path.join("c:\\Users\\KIIT0001\\Desktop\\CCL FINAL", "ML_System_Explanation_v2.pdf")
pdf.output(pdf_path)
print(f"Successfully generated {pdf_path}")

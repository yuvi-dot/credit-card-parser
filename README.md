# 💳 Credit Card Statement Parser

A powerful, secure, and user-friendly tool to extract key financial data from your credit card statements. This application runs locally on your machine, ensuring your sensitive financial data never leaves your computer.

 Features

- Multi-Bank Support: Currently supports American Express, Chase, HDFC, ICICI, and Wells Fargo.
- Privacy First: All processing happens locally. No data is uploaded to any server.
- Batch Processing: Upload multiple PDF statements at once.
- Smart Extraction: Automatically detects the bank issuer and extracts:
    - Card Last 4 Digits
    - Payment Due Date
    - Minimum Amount Due
    - Total Amount Due
- Interactive Dashboard: Visualize your financial data with beautiful charts.
- Data Export: Download your parsed data as CSV or Excel for further analysis.

 Getting Started

 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

 Installation

1.  Clone the repository (if applicable) or download the source code.
2.  Navigate to the project directory:
    
    cd credit-card-parser
    
3.  Install dependencies:
    
    pip install -r requirements.txt
    

 Running the Application

1.  Start the Streamlit app:
    
    streamlit run app.py
    
2.  Your default web browser will open automatically at `http://localhost:8501`.

 Usage Guide

1.  Upload Statements: In the sidebar, click "Choose PDF files" and select one or more credit card statements.
2.  View Results: The app will process each file and display a summary table of the extracted data.
3.  Analyze: Check the interactive charts to understand your total liabilities.
4.  Download: Click the "Download Results as CSV" or "Download Results as Excel" buttons to save the data.

 For Developers

 Adding a New Parser

1.  Create a new file in the `parsers/` directory (e.g., `citi.py`).
2.  Inherit from `BaseParser` and implement the `parse()` method.
3.  Add the new parser to `PARSER_MAP` in `main.py`.
4.  Update `detector.py` to identify the new issuer.

 Project Structure

- `app.py`: Main Streamlit application.
- `main.py`: Core logic mapping issuers to parsers.
- `detector.py`: Logic to detect which bank issued the PDF.
- `parsers/`: Individual parser implementations.
- `utils/`: Helper functions for PDF reading and text cleaning.

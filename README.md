# Financial Data Pipeline: International Expense Normalizer

A data processing pipeline and interactive dashboard designed to automate currency conversion and visualize international expenses. This tool integrates with external REST APIs to fetch real-time exchange rates and applies data normalization techniques for financial reporting.

## Core Functionalities
* **Currency Normalization:** Automated conversion from USD/EUR/GBP to BRL using real-time API data.
* **Data Transformation:** Processing and cleaning of raw transaction data using the Pandas library.
* **Visualization Layer:** Interactive dashboard for categorical analysis and KPI tracking.

## Technical Stack
* **Language:** Python 3.x
* **Data Management:** Pandas
* **Interface:** Streamlit
* **API Integration:** Requests (REST API)

## Project Structure
```text
├── code/
│   ├── panel.py          # Streamlit UI implementation
│   └── processing.py     # Business logic and API integration
├── data/
│   └── .gitkeep          # Directory for CSV source files
├── .gitignore            # Version control exclusion rules
├── requirements.txt      # Project dependencies
└── README.md             # Technical documentation

Setup Instructions
Clone the repository:

Bash
git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
Install dependencies:

Bash
pip install -r requirements.txt

Execution:

Bash
streamlit run code/panel.py

Development Roadmap
[ ] Implement error handling for API timeouts.

[ ] Add support for historical exchange rate lookups.

[ ] Export normalized data to Parquet/Excel formats.
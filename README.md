# HeadHunter Vacancy Parser & Analytics

A comprehensive tool for parsing job vacancies from HeadHunter API with advanced analytics capabilities for salary analysis, skill extraction, and job market insights.

## 📋 Overview

This project provides a complete pipeline for:
- Scraping job vacancies from HeadHunter API
- Filtering and cleaning raw vacancy data
- Analyzing salary distributions across different roles
- Extracting and normalizing skill requirements
- Visualizing job market trends

## 🚀 Features

### Data Collection
- **Multi-query search**: Search for multiple job titles simultaneously (DevOps, System Administrator, Network Engineer)
- **Geographic filtering**: Support for multiple regions (Moscow, St. Petersburg)
- **Proxy support**: Automatic proxy rotation to avoid rate limiting
- **Skill extraction**: Retrieves and formats key skills from detailed vacancy pages

### Data Processing
- **Data normalization**: Converts nested JSON structures into flat DataFrames
- **Salary normalization**: Converts different currencies to RUB for comparison
- **Keyword filtering**: Filters vacancies by job title keywords
- **Data cleaning**: Removes redundant or empty columns

### Analytics Modules

#### Salary Analysis (`salary.ipynb`)
- Salary distribution histograms
- Violin plots for salary comparison across roles
- Currency conversion and normalization

#### Skills Analysis (`skills.ipynb`)
- Top 15 skills extraction per role
- Skill normalization and categorization
- Visual comparison of skill requirements

#### Market Analysis (`other.ipynb`)
- Experience level distribution
- Work schedule analysis
- IT accreditation impact

## 📁 Project Structure
```
.
├── main.py                 # Main execution script
├── requirements.txt       # Python dependencies
├── parsers/
│   ├── base_parser.py    # Base parser with proxy and retry logic
│   └── hh_parser.py      # HeadHunter API parser
├── utils/
│   └── helpers.py        # DataFrame building utilities
├── analytics/
│   ├── filter.ipynb      # Data filtering notebook
│   ├── salary.ipynb      # Salary analysis notebook
│   ├── skills.ipynb      # Skills analysis notebook
│   └── other.ipynb       # Additional analytics
└── saved_data/           # Output directory for CSV files
    └── filtered/         # Filtered vacancy data
```

## 🔧 Installation

1. Clone the repository:
```bash
git clone https://github.com/ehaxi/ParserHH.git
cd ParserHH
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## 📊 Usage

### Basic Data Collection

Run the main script to collect vacancies:

```python
python main.py
```

Configuration options in `main.py`:

```python
per_page = 1          # Vacancies per page
period = 90           # Days to look back
pages_to_parse = 1    # Number of pages to parse
skills_search = True  # Extract detailed skills

vacancies_to_search = ["DevOps", "Системный администратор", "Сетевой инженер"]
areas = {1: "msk", 2: "spb"}
```

### Data Filtering

Use `filter.ipynb` to clean and filter raw data:

```python
# Filter by keywords
keywords = {
    "devops": ["devops"],
    "sysadmin": ["систем", "sys", "админ"],
    "neteng": ["сетев", "network"]
}

data = filter_by_keywords(data, keywords)
```

### Analytics

Run the Jupyter notebooks for different analyses:

```bash
jupyter notebook analytics/salary.ipynb     # Salary analysis
jupyter notebook analytics/skills.ipynb     # Skills extraction
jupyter notebook analytics/other.ipynb      # Market trends
```

## 📈 Example Visualizations

The analytics generate several visualizations:

1. **Salary Distribution**: Histograms comparing salaries across roles
2. **Violin Plots**: Distribution shapes and outliers
3. **Skills Bar Charts**: Top required skills per position
4. **Experience Distribution**: Experience requirements across roles
5. **Schedule Analysis**: Remote vs office work distribution

## ⚙️ Configuration

### Parser Settings

- `per_page`: Number of vacancies per API request (max 100)
- `period`: Time range for vacancy search (days)
- `pages_to_parse`: Number of result pages to fetch
- `skills_search`: Enable/disable detailed skill extraction

### Proxy Configuration

The parser automatically fetches and rotates free proxies from `free-proxy-list.net`. You can modify proxy behavior in `base_parser.py`.


## 🔄 Data Flow

1. **Collection**: `main.py` → `HHParser` → API requests
2. **Processing**: Raw JSON → DataFrame normalization
3. **Storage**: CSV files in `saved_data/`
4. **Filtering**: Keyword-based filtering → `filtered/` directory
5. **Analysis**: Jupyter notebooks for visualization

## 🛠️ Dependencies

- `pandas`: Data manipulation and analysis
- `numpy`: Numerical operations
- `matplotlib`: Data visualization
- `requests`: HTTP requests to HeadHunter API
- `beautifulsoup4`: Proxy list parsing
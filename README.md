# Countries Database Final Project

A database of every country in the world, with data on population, area, region, languages, capital city, and more. Final project uses APIs, data visualization/analysis.

## API

This project uses the [REST Countries](https://https://restcountries.com/) API.

## Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/szouga/python-intro-final-project.git
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   pip install requests

## Usage

```bash
python main.py region-name
```

Describe what happens when the program runs — what prompt(s) appear and what the user can do.:
When program runs, user can input a region like Americas, Asia .etc and data information of countries from that region will appear.

## CLI Interactions

Describe each interaction your CLI supports. For example:

- **Filter by region** — enter a region name to see all matching records
- **Look up by name** — enter a name to see details for one specific record

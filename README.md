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
python main.py "insert user preferred region choice"
```

Describe what happens when the program runs — what prompt(s) appear and what the user can do.:
When program runs, user can input a region like Americas, Asia .etc and data information of countries from that region will appear.

A bar chart with all countries' populations from the region chosen will appear to view which country has the smallest population and
which country has the largest population depending on the region chosen by the user.

## CLI Interactions

Describe each interaction your CLI supports. For example:

- **Filter by region** — enter a region name to see all matching records

## Visualization

Displays a bar chart of every country's population dependent on the countries from the region the user chose.
A bar chart is best so the user can compare which countries have a higher or lower population than others.

## Video Demo Link

https://youtu.be/EUFpFj1nzco

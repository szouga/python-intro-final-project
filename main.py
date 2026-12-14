import os
import requests
from dotenv import load_dotenv
import argparse
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter


load_dotenv()

#url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"
API_URL = "https://api.restcountries.com/countries/v5"  

def fetch_data():
    """Fetch data from the API. Returns the raw JSON response, or an empty list on failure."""
    try:
        API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

        if not API_KEY:
            print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
            exit()

        headers = {"Authorization": f"Bearer {API_KEY}"}
        response = requests.get(API_URL, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []


def process_data(data):
    """Extract and transform the fields you need. Returns a list of dictionaries."""
    
    
    countries_data = data.get("data", {}).get("objects", [])
    countries_list = []
    unknown = "Unknown"
    for country in countries_data:
        capitals = country.get('capitals')
        languages = country.get("languages", [])
        languages_list = [lang.get("name", "Unknown") for lang in languages]
        
        name = country.get("names", {}).get("common") or unknown
        abbreviation = country.get("codes", {}).get("alpha_3") or unknown
        flag_description = country.get("flag", {}).get("description") or unknown
        region = country.get("region") or unknown
        government_type = country.get("government_type") or unknown
        
        population = country.get("population") or 0
        
        
        
        if capitals:
            capitals = capitals[0]['name']
            
        else:
            capitals = "Unknown"
            
        clean_country_data = {
            "name": name,
            "abbreviation": abbreviation,
            "capital": capitals,
            "flag description": flag_description,
            "region": region,
            "government_type": government_type,
            "language": languages_list,
            "population": population
        }
        
        
        countries_list.append(clean_country_data)
    return countries_list
    
    
    
    


def display_results(results):
    """Print results to the terminal in a readable format."""
    
    if not results:
        print("No results found.")
        return
    print(f"\n{len(results)} result(s) found:")
    print("-" * 40)

    for i in results:
        print(f"Country: {i["name"]}")
        print(f"  Region:     {i["region"]}")
        print(f"  Population: {i["population"]:,}")
        print(f"  Capital: {i["capital"]}")    
        print(f"  Abbreviation: {i["abbreviation"]}")
        print(f"  Flag: {i["flag description"]}")
        print(f"  Type of government: {i["government_type"]}")
        print(f"  Language(s) spoken: {', '.join(i["language"])}")
        print("-" * 40)
        
    #code below is only for creating and displaying the chart
    
    
    #filter out 0-population entries (log scale cannot plot 0) and sort largest to smallest
    def get_population(country):
        return country["population"]
    
    ordered_results = []
    for country in results:
        if country["population"] > 0:
            ordered_results.append(country)
    #sort in place from 
    ordered_results.sort(key=get_population)
    
    labels = [r["name"] for r in ordered_results]
    values = [r["population"]/1000000 for r in ordered_results]
    population_labels = [f"{r['population']:,}" for r in ordered_results]
    
    plt.figure(figsize=(12, 6))
    bars = plt.bar(labels, values)

    #use a log scale so countries in the thousands remain clearly visible
    plt.yscale("log")
    ax = plt.gca() #get current axes
    ax.yaxis.set_major_formatter(ScalarFormatter())
    ax.ticklabel_format(style='plain', axis='y')
    
    #place exact formatted population numbers above each bar
    plt.bar_label(bars, labels=population_labels, padding=5, fontsize=10)
    
    #rotate country names so they don't overlap
    plt.xticks(rotation=45, ha="right")
    plt.ylabel("Population (in millions, log scale)")
    plt.suptitle(f"Countries' population by region", fontsize=14, fontweight='bold')
    
    
    #add headroom above the tallest bar so rotated labels don't clip the top border
    plt.ylim(top=max(values)*5)
    
    plt.tight_layout
    
    #reserve space at the bottom for figtext below the country names
    plt.subplots_adjust(bottom=0.28, top=0.90)
    plt.figtext(0.5, 0.02, f"Region: {ordered_results[0]['region']}", ha="center", va="bottom", fontsize=11)
    
    plt.savefig("population_by_region.png")
    plt.show()
    
    # plt.bar(labels, values)
    # plt.bar_label = [r["population"] for r in results]
    # # plt.xlabel("Region")
    # plt.ylabel("Population (in millions)")
    # #plt.title("Countries' population by region")
    # plt.figtext(0.5, 0.01, "Countries' population by region", ha="center", va="bottom")
    # plt.suptitle(f"Region: {results[0]['region']}")
    # plt.tight_layout()
    # plt.savefig("population_by_region.png")
    # plt.show()
        
    return results


def main():
    #receive user input
    parser = argparse.ArgumentParser(description="Query country data by region.")
    parser.add_argument("region", help="The region to filter by (e.g Americas)")
    args = parser.parse_args()
    query = args.region
    
    #fetch data
    data = fetch_data()
    if not data:
        return
    
    #process data
    records = process_data(data)
    if not records:
        print("No data returned")
        return
    
    #in the case that user doesn't input a request
    if not query.strip():
        print("No input was given. Please try again")
        return
    
    results = [i for i in records if i['region'].lower() == query.lower()]
        
    if not results:
        print(f"Results not found for this region: {query}")
        return
        
    display_results(results)

if __name__ == "__main__":
    main()


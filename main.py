import os
import requests
from dotenv import load_dotenv
import argparse
import matplotlib.pyplot as plt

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
        
    #fake testing data
    # labels = ["A", "B", "C", "D"]
    # values = [42, 78, 31, 55]

    labels = [r["region"] for r in results]
    values = [r["population"] for r in results]
    plt.bar(labels, values)
    plt.xlabel("Region")
    plt.ylabel("Population")
    plt.title("Countries' population by region")
    plt.tight_layout()
    plt.savefig("population_by_region.png")
    plt.show()
        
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


import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"
headers = {"Authorization": f"Bearer {API_KEY}"}

#Accessing data
try:
 response = requests.get(url, headers=headers)
 response.raise_for_status()
 data = response.json()
except requests.exceptions.RequestException as e:
    print(f"Error: {e}")
    exit()
    
countries = data["data"]["objects"]
#print(countries)

#clean data
cleaned = []
for country in countries:
    capital_list = country.get("capitals")
    cleaned.append({
        "name": country["names"]["common"],
        "capital": capital_list[0]["name"] if capital_list else "N/A",
        "region": country["region"],
        "population": country["population"]
        })
#print(cleaned)
#print(cleaned[0]['name'])
#results = [country for country in cleaned if 'Abkhazia' in country["name"]]
#print(results)

try:
    while True:
        print('''
        === Country Explorer ===
        1. Search by name
        2. Filter by region
        3. Quit
    ''')
        option = int(input("Choose an option (1-3):"))
        if option <1 or option >3:
            print("Invalid choice. Please enter a number between 1 and 3.")
        else:
            print(f"You selected option {option}.")
    #Add Value Error for not integer input
        if option == 1:
            search = input("Enter a country name to search: ").strip().lower()
            if search:
                results = [country for country in cleaned if search in country["name"].lower()]

                if results:
                    print(f"\n{'Country':<20} {'Capital':<20} {'Region':<20} {'Population':>15}")
                    print("-" * 86)
                    sorted_countries = sorted(results, key=lambda c: c["population"], reverse=True)
                    for c in sorted_countries[:10]:
                        print(f"{c['name']:<20} {c['capital']:<20} {c['region']:<20} {c['population']:>15,}")
                else:
                    print(f"No matches found for '{search}'. Try adjusting your search criteria.")
            else:
                print("Please enter a search query.")
    
        elif option == 2:

            search = input("Enter a region name to search: ").strip()
            if search:
                results = [country for country in cleaned if search in country["region"]]

                if results:
                    print(f"\n{'Country':<20} {'Capital':<20} {'Population':>15}")
                    print("-" * 56)
                    sorted_countries = sorted(results, key=lambda c: c["population"], reverse=True)
                    for c in sorted_countries[:10]:
                        print(f"{c['name']:<20} {c['capital']:<20} {c['population']:>15,}")
                else:
                    print(f"No matches found for '{search}'. Try adjusting your search criteria.")
            else:
                print("Please enter a search query.")
            

        elif option == 3:
            print("Program terminated.Thank you and Goodbye!")
            break
except ValueError:
    print("Invalid choice. Please enter a number between 1 and 3.")




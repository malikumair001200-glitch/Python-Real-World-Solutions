import pandas as pd
import requests

# Website ka link jahan table mojood hai
url = "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)"

# User-Agent header add karein taake 403 Forbidden error na aaye
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

# Request send karein aur HTML content pandas ko dein
response = requests.get(url, headers=headers)
tables = pd.read_html(response.text)

# Data scrape kar ke Excel mein save karein
tables[2].to_excel("country_gdp_data.xlsx", index=False)

print("Data successfully saved to Excel!")

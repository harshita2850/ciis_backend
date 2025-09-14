import requests

def get_annual_rainfall(lat, lon, year):
    start_date = f"{year}0101"
    end_date = f"{year}1231"
    url = (
        "https://power.larc.nasa.gov/api/temporal/daily/point"
        f"?parameters=PRECTOTCORR"
        f"&community=AG"
        f"&start={start_date}&end={end_date}"
        f"&latitude={lat}&longitude={lon}"
        f"&format=JSON"
    )

    response = requests.get(url, timeout=30)
    if response.status_code != 200:
        print(f"Error: HTTP {response.status_code} returned from API.")
        return None

    data = response.json()
    try:
        daily_values = data["properties"]["parameter"]["PRECTOTCORR"]
       
        total_rainfall = sum(daily_values.values())
        return total_rainfall
    except KeyError:
        print("Error: Unexpected response format. Verify coordinate, year, and parameter.")
        return None

# Example usage:
# lat, lon, year = 23.2599, 77.4126, 2023
# rainfall = get_annual_rainfall(lat, lon, year)
# print(rainfall)

import requests
import json

def get_gwd(state , district) : 
    url= f"https://indiawris.gov.in/Dataset/Ground%20Water%20Level?stateName={state}&districtName={district}&agencyName=CGWB&startdate=2023-11-01&enddate=2023-11-01&download=true&page=0&size=500"
    res = requests.post(url).text
    res = json.loads(res)
    return -res[0]['dataValue']

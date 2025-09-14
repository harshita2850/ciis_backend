from calculations import water_requirements , water
from aquifer import get_soil_type
from rainfall import get_annual_rainfall
from slope import get_mean_slope
from groundwater import get_gwd
from llm import openai_sugg
# Path to your raster file
def conglomerate(state, district ,lat, lon, year, members, area, roof_type, tif_file = "aquifer.tif"):
    soil = get_soil_type(tif_file, lat, lon)
    rainfall = get_annual_rainfall(lat, lon, year)
    gwd = get_gwd(state , district)
    slope = get_mean_slope(lat, lon)
    req = water_requirements(members)
    avail = water(area, roof_type, rainfall)
    ans =  {
        "soil": soil,
        "rainfall": rainfall,
        "slope": slope,
        "water_requirements": req,
        "water_availability": avail,
        "groundwater" : gwd,
        "area" : area , 
        "state" : state , 
        "district" : district , 
        "roof_area"  : area , 
        "roof_type" : roof_type       
        
        
    }
    sugg = openai_sugg(ans)
    ans["recharge_type"] = sugg
    return ans
    
    
    
# Example usage:
# result = conglomerate("Madhya Pradesh", "Bhopal",23.2599, 77.4126, 2023, 4, 100,"tiles", "aquifer.tif")
# print(result)
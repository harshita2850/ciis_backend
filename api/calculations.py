coefficients = {
    "tiles": 0.85,
    "corrugated_metal_sheets": 0.80,
    "soil_slope_less_10": 0.15,
    "rocky_material": 0.35,
    "downtown": 0.825,
    "neighbourhood": 0.60,
    "single_family": 0.40,
    "multi_units_detached": 0.50,
    "multi_units_attached": 0.675,    
    "suburban_residential": 0.325,
    "apartments": 0.60,
    "industrial_light": 0.60,
    "industrial_heavy": 0.75,
    "parks_cemeteries": 0.175,
    "playgrounds": 0.275,
    "railroad_yard": 0.275,
    "unimproved_land": 0.20,
    "asphaltic_concrete_pavement": 0.825,
    "brick_pavement": 0.775
}

def water_requirements (members) : 
    return members*10*365

def water ( area, roof_type, rainfall  ) :
    return area * coefficients[roof_type] * 0.80 * rainfall 

from openai import OpenAI
import dotenv
import os

# Load environment variables from .env file
dotenv.load_dotenv()

# Get the OpenAI API key from environment variables
OPENAI_KEY = os.getenv('OPENAI_API_KEY')

client = OpenAI(api_key=OPENAI_KEY)
def openai_sugg(site_data): 
    prompt = f"""
    
You are a civil/water resources engineer tasked with designing the most suitable Artificial Recharge Structure (ARS) for the given site conditions.  

Site data:
    Site type: {site_data.get('soil', 'N/A')}
    Rainfall data: {site_data.get('rainfall', 'N/A')} mm
    Slope: {site_data.get('slope', 'N/A')}
    Water requirements: {site_data.get('water_requirements', 'N/A')}
    Water availability: {site_data.get('water_availability', 'N/A')}
    Groundwater depth: {site_data.get('groundwater', 'N/A')}
    Area: {site_data.get('area', 'N/A')}
    State: {site_data.get('state', 'N/A')}
    District: {site_data.get('district', 'N/A')}
    Roof area: {site_data.get('roof_area', 'N/A')}
    Roof type: {site_data.get('roof_type', 'N/A')}
    

**Task:**  
1. Suggest the most suitable ARS type (e.g., recharge pit, recharge well, percolation tank, check dam, recharge shaft) with justification.  
2. Using the following formulas, calculate volumes, dimensions, and cost estimation:  

Formulas:  
- Monthly captured volume: captured_volume_monthly = Σ( area * monthly_rainfall_mm/1000 * runoff_coeff )  
- Annual captured water: annual_capture = Σ(captured_volume_monthly)  
- Required pit/tank volume: required_pit_volume = design_factor * peak_month_capture  
- Pit/tank dimensions: pit_dimensions = choose_dimensions(required_pit_volume, considering site constraints)  
- BOQ calculations:  
    - excavation_volume = pit_dimensions.volume + allowance  
    - gravel_volume = fraction_of_pit * pit_dimensions.volume  
    - concrete_volume = lining_area * lining_thickness  
    - pipe_length = layout_length + allowances  
    - cost = Σ(unit_price[i] * quantity[i]) + labour + equipment + contingency  
- Percent of demand met: percent_demand_met = min(1, annual_capture / household_annual_demand)  
- Payback period: payback_years = capital_cost / annual_cost_saved (if replacing tanker water)  

**Output format:**  
- Recommended ARS type and justification  
- Key design parameters (storage volume, dimensions)  
- Bill of Quantities (excavation, gravel, concrete, pipe, etc.)  
- Cost estimation (breakdown + total)  
- Percent of demand met by captured water  
- Make sure all the prices are in Indian National Rupee 
- Make sure while estimating the cost of the items they must match market specific prices


Make sure all assumptions (like runoff coefficient, labour rates, lining thickness, etc.) are clearly stated.  

    """

    response = client.chat.completions.create(
        model="gpt-4o",  # or "gpt-4o-mini" if you want faster/cheaper
        messages=[
            {"role": "system", "content": "You are a hydrogeology expert specializing in groundwater recharge."},
            {"role": "user", "content": prompt}
        ]
    )

    return (response.choices[0].message.content)

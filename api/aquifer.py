import rasterio
from pyproj import Transformer
import math
import pandas as pd

df = pd.read_excel('aquifer.xlsx')  
# soil color → type mapping
soil_type = {
    "rgb(254,254,208)": "alluvium",
    "rgb(255,152,49)": "laterite",
    "rgb(209,255,233)": "basalt",
    "rgb(176,255,176)": "sandstone",
    "rgb(255,177,177)": "shale",
    "rgb(255,208,64)": "limestone",
    "rgb(110,160,254)": "granite/schist",
    "rgb(201,143,255)": "quartzite",
    "rgb(254,209,255)": "charnockite",
    "rgb(124,208,0)": "khondalites",
    "rgb(209,208,254)": "gneiss",
    "rgb(254,216,177)": "basement gneissic complex",
    "rgb(96,203,255)": "intrusive"
}

# preprocess soil colors for distance calc
soil_colors = {
    tuple(map(int, k[4:-1].split(','))): v
    for k, v in soil_type.items()
}

def get_soil_type(tif_file: str, lat: float, lon: float) -> str:
    """
    Given a raster (.tif) file and lat/lon coordinates,
    return the nearest soil type based on RGB color match.
    """
    # Convert lat/lon to raster CRS (EPSG:3857 assumed here)
    transformer = Transformer.from_crs("EPSG:4326", "EPSG:3857", always_xy=True)
    x, y = transformer.transform(lon, lat)

    with rasterio.open(tif_file) as src:
        row, col = src.index(x, y)
        pixel = src.read(window=((row, row+1), (col, col+1)))[:, 0, 0]
        r, g, b = pixel.tolist()

    # find nearest soil color
    def color_distance(c1, c2):
        return math.sqrt(sum((a - b) ** 2 for a, b in zip(c1, c2)))

    nearest_color = min(soil_colors.keys(), key=lambda c: color_distance(c, (r, g, b)))
    soil  = soil_colors[nearest_color]
    df['Principle Aquifer'] = df['Principle Aquifer'].str.lower()
    row  = df[df['Principle Aquifer'] == soil]
    return row.to_json(orient='records')






# Example usage:
# soil = get_soil_type("aquifer.tif", 24.2599, 77.4126)
# print("Nearest Soil Type:", soil)

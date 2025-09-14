import ee

# Initialize Earth Engine
ee.Initialize(project="isro-ps-4")

def get_mean_slope(lat: float, lon: float, buffer_radius_m: int = 5000) -> float:

    # Create point and buffer
    point = ee.Geometry.Point(lon, lat)
    area = point.buffer(buffer_radius_m)

    # Load SRTM DEM and compute slope
    dem = ee.Image("USGS/SRTMGL1_003")
    slope = ee.Terrain.slope(dem)

    # Reduce to mean slope
    mean_dict = slope.reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=area,
        scale=30,
        maxPixels=1e9
    )

    return mean_dict.get("slope").getInfo()

# Example usage:
# slope_val = get_mean_slope(23.2599, 77.4126, 5000)
# print(f"Mean slope: {slope_val:.2f}°")

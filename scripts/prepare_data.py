import geopandas as gpd
from pathlib import Path

raw_path = Path("data/raw/wa_state_trails.geojson")
processed_dir = Path("data/processed")
processed_dir.mkdir(parents=True, exist_ok=True)
output_path = processed_dir / "wa_state_trails_clean.geojson"

gdf = gpd.read_file(raw_path)

gdf = gdf.dropna(subset=["geometry"])
gdf = gdf.to_crs(epsg=4326)

gdf["geometry"] = gdf["geometry"].simplify(tolerance=0.0001, preserve_topology=True)

gdf.to_file(output_path, driver="GeoJSON")
print(f"Saved {len(gdf)} rows to {output_path}")

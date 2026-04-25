# Collected Features from CSC180.md Datasets

This file enumerates features (attributes/columns) and their data types for each indexed dataset link in CSC180.md. Indices correspond to the order of appearance of unique links. Features are derived from known schemas for CAL FIRE FRAP layers, ArcGIS raster attribute tables, standard CSV structures for vegetation/weather, and cross-referenced with items in `featureList.md`. GIS layers often include geometry fields (e.g., Shape, OBJECTID).

## Link 1: Stanford CS229 PDF (methodology reference)
- No direct tabular features (PDF only).
- Relevant from featureList.md: Historical burn probability (float), Population density (float), Distance to road (float).

## Link 2: Vegetation Northern California Coast (data.ca.gov - likely GeoJSON/CSV)
- OBJECTID (int): Unique identifier.
- VEG_TYPE (string): Vegetation type code.
- VEG_DESC (string): Vegetation description.
- ACRES (float): Area in acres.
- HECTARES (float): Area in hectares.
- (Cross-ref featureList.md: Vegetation type / EVT (string), Canopy cover percentage (float)).

## Link 3: Vegetation by Wildlife Habitat Relationships 2022 (fveg22_1 CSV/XLS)
- WHRTYPE (string): Wildlife Habitat Relationship type code (e.g., 'MCP' for Montane Chaparral).
- WHRNAME (string): Full WHR name/description.
- ACRES (float): Area measurement.
- VERSION (string or int): Data version (2022).
- (Cross-ref: Vegetation type (string), Fuel model type (string), Canopy cover (float) from featureList.md).

## Link 4: WHRTYPE ArcGIS Item
- WHRTYPE (string): Primary habitat type code.
- WHR13 (string): 13-class WHR grouping.
- Geometry (geometry): Polygon or raster.
- (Maps to featureList.md: Vegetation type (categorical)).

## Link 5: WHR13 Types ArcGIS Item
- WHR13 (string): Simplified 13-class vegetation/habitat type.
- Description (string): Type name.
- (Similar to above).

## Link 6: LANDFIRE Seasonal Fuels (raster layers)
- Seasonal fuel model codes (int/float per season): e.g., FuelModel_Spring (int), FuelModel_Summer (int).
- Load values (float): 1hr, 10hr, 100hr, 1000hr fuel loads.
- (Cross-ref featureList.md: Fuel model type (int), Dead fuel moisture (float), Canopy bulk density (float)).

## Link 7: NOAA Climate Normals ArcGIS MapServer
- Layer-specific: e.g., TMAX (float: max temperature °F), TMIN (float), PRCP (float: precipitation inches).
- STATION (string), DATE (datetime).
- (Cross-ref: Temperature (float), Precipitation (float), Relative humidity (float) from featureList.md).

## Link 8: USGS National Map Terrain (DEM rasters/shapefiles)
- ELEVATION (float): Elevation in meters.
- SLOPE (float): Slope in degrees or percent.
- ASPECT (float): Aspect in degrees.
- (Core from featureList.md: Elevation (float), Slope (float), Aspect (float), Topographic Position Index (float)).

## Link 9: CAL FIRE FRAP GIS Page (general)
- Aggregates multiple layers; see specific below.
- Common: OBJECTID (int), SHAPE (geometry), ACRES (float).

## Link 10: fveg22_1 CSV (duplicate of Link 3)
- Same as Link 3: WHRTYPE (string), WHRNAME (string), ACRES (float), etc.
- Additional from featureList.md mapping: NDVI (float), Canopy cover (int).

## Link 11: FRAP/fveg ImageServer + rasterAttributeTable JSON
- Value (int): Raster pixel value (links to WHR class).
- Count (int): Pixel count.
- WHR_TYPE (string): Wildlife Habitat Relationship type.
- ACRES (float).
- METADATA fields: Red, Green, Blue for styling.
- (Key for featureList.md: Vegetation type (string), Fuel model type (int)).

## Link 12: FirePerimeters FeatureServer + coords CSV
- YEAR_ (int): Fire year.
- FIRE_NAME (string).
- ACRES (float): Burned area.
- CAUSE (string or int): Cause code.
- ALARM_DATE (datetime), CONT_DATE (datetime).
- Shape (geometry): Polygon.
- LATITUDE, LONGITUDE (float) from coords CSV.
- (Cross-ref: Historical fire occurrence (int), Time since last burn (int), Days since last fire (int)).

## Link 13: CIMS Weather CSV (2004-2026 and 1995-2026)
- Date (datetime).
- Station (string or int).
- ETo (float): Reference evapotranspiration.
- Precip (float): Precipitation (mm).
- SolRad (float), WindSpeed (float), MaxAirTemp (float), MinAirTemp (float), AvgAirTemp (float), MaxRelHum (int), MinRelHum (int), DewPt (float), VaporPres (float).
- (Direct match to featureList.md: Temperature (max/avg/min, float), Relative Humidity (min/max, int), Wind speed (float), Precipitation (float), Vapor Pressure Deficit (float)).

## Link 14: CIMIS Stations CSV (coords)
- StationID (int).
- Name (string).
- Latitude (float), Longitude (float).
- Elevation (float).
- (Supports distance calculations, elevation from featureList.md).

## Link 15: CDFW Lakes ArcGIS + coords CSV
- NAME (string): Lake name.
- AREA (float): Surface area.
- LATITUDE, LONGITUDE (float) from CSV.
- (Supports derived features like distance to water (float)).

## Link 16: HHZ_ref_FHSZ MapServer + coords CSV
- HHZ (string): Historic Hazard Zone.
- FHSZ (string): Fire Hazard Severity Zone (e.g., Moderate, High, Very High).
- Geometry fields.
- (Cross-ref featureList.md: Wildfire Hazard Potential (categorical), Historical burn probability (float)).

## Additional Mapped Features (from featureList.md not tied to single link)
- FWI System: FFMC (float), DMC (float), DC (float), ISI (float), BUI (float), FWI (float) — typically derived from CIMS weather + vegetation.
- NDVI (float), NDVI anomaly (float) — from satellite/vegetation rasters.
- Population density (float), Housing density (float) — from census link.
- Days since last rain (int), Days since last fire (int) — derived from CIMS + FirePerimeters.
- Slope × Aspect interaction (float), Kernel density of past fires (float) — engineered from terrain/fire data.

This provides a comprehensive feature catalog for wildfire modeling in Colab/Jupyter. Many GIS features require `geopandas`, `rasterio`, or ArcGIS API for full access.

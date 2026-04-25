
Start with these 15–20 features (very achievable):

**Core Features (with dataset link indices from collectedFeatures.md / CSC180.md):**

**a - Temperature (max, avg), Relative Humidity (min), Wind speed, Precipitation (7-day)**
Primarily from Link 13 (CIMS weather CSVs: MaxAirTemp, AvgAirTemp, MinRelHum, WindSpeed, Precip). Derived 7-day aggregates possible from time-series. Supplemental from Link 7 (NOAA normals).

**b - FFMC, DMC, DC, ISI, BUI, FWI**
Derived/computed from Link 13 (CIMS weather) + Link 3/10/11 (fveg vegetation). Not direct columns; use Canadian FWI formulas on weather + fuel data.

**c - NDVI (current and anomaly)**
From Link 10 (fveg22_1 additional mapping), Link 2/3 (vegetation layers), and satellite rasters referenced in Link 11. Anomaly requires temporal comparison.

**d - Elevation, Slope, Aspect**
Directly from Link 8 (USGS Terrain DEMs: ELEVATION, SLOPE, ASPECT). Also partially in Link 14 (CIMIS stations elevation).

**d - Days since last rain, Days since last fire**
Derived from Link 13 (CIMS Precip for rain) + Link 12 (FirePerimeters dates for last fire). See additional mapped section in collectedFeatures.md.

**e - Historical burn probability, Population density, Distance to road**
From Link 1 (methodology reference), Link 16 (HHZ/FHSZ for hazard/burn prob), census link (population density, not numbered in collectedFeatures but referenced). Distance to road is engineered (requires road layers not directly listed).

**f - Canopy cover, Fuel model type**
From Link 3/10/11 (fveg: WHRTYPE/WHRNAME implies fuel, canopy mapping), Link 6 (LANDFIRE seasonal fuels/fuel models).








** Additional Features ** 

1. Temporal / Time-Based Features

    Day of year ( Julian day or sine/cosine encoded )
    Month
    Season ( categorical or encoded )
    Days since last rain
    Days since last fire in the area
    Forecast horizon (1 week, 3 weeks, 1 month, 3 months)
    Historical fire occurrence in last 1/5/10 years (count or binary)
    Fire season indicator (yes/no)

2. Weather & Fire Weather Features (Most Important Group)

    Temperature (current, max, min, 7-day average, trend)
    Relative humidity (current, min, average)
    Wind speed (average, max, gust)
    Wind direction
    Precipitation (last 24h, 7-day total, 30-day total)
    Drought indices:
        Palmer Drought Severity Index (PDSI)
        Standardized Precipitation Index (SPI)
        Keetch-Byram Drought Index (KBDI)
    Canadian Fire Weather Index (FWI) system variables:
        Fine Fuel Moisture Code (FFMC)
        Duff Moisture Code (DMC)
        Drought Code (DC)
        Initial Spread Index (ISI)
        Build-up Index (BUI)
        Fire Weather Index (FWI)
    Vapor Pressure Deficit (VPD)
    Dew point
    Relative humidity + temperature interaction (heat index)

3. Vegetation & Fuel Features (from LANDFIRE or satellite)

    Normalized Difference Vegetation Index (NDVI) — current and 30-day change
    Enhanced Vegetation Index (EVI)
    Normalized Difference Moisture Index (NDMI)
    Vegetation type / Existing Vegetation Type (EVT)
    Canopy cover percentage
    Canopy height
    Canopy base height
    Canopy bulk density
    Fuel model type (Scott & Burgan 40 or 256 classes)
    Live fuel moisture content (estimated)
    Dead fuel moisture (1-hr, 10-hr, 100-hr, 1000-hr)
    Vegetation density / biomass
    Recent vegetation stress (NDVI anomaly)

4. Topographic & Terrain Features

    Elevation
    Slope (degrees or percent)
    Aspect (compass direction or sine/cosine)
    Topographic Position Index (TPI)
    Terrain ruggedness
    Heat load index
    Slope × Aspect interaction (important for fire spread)

5. Historical Fire & Burn History Features

    Burn probability (from national models like FSim or Wildfire Risk to Communities)
    Historical fire density (fires per km² in last 5/10/20 years)
    Time since last burn
    Fire intensity / severity of previous fires
    Wildfire Hazard Potential (WHP) index
    Annual burn probability (pre-computed)
    Conditional flame length
    Flame length exceedance probability (4ft, 8ft, 20ft)

6. Human & Infrastructure Features

    Distance to nearest road
    Distance to nearest town/city
    Population density
    Housing density
    Distance to wildland-urban interface (WUI)
    Power line density
    Camping/recreational site density
    Human-caused fire probability (from historical ignitions)
    Socioeconomic vulnerability index

7. Derived / Engineered Spatial Features (Very Educational for Students)

    Kernel density of past fires (various bandwidths)
    Average NDVI / FWI in 5km, 10km, 20km radius
    Elevation difference to neighboring cells
    Fire spread direction potential (based on wind + slope)
    Neighbor fire activity (FRP from VIIRS in adjacent cells)
    Climate zone
    Ecoregion type
    Latitude and longitude (or transformed coordinates)

8. Target / Output Variables (What the Model Predicts)

    Wildfire occurrence probability (binary or probabilistic)
    Fire risk score (0–1 or 0–10)
    Expected burn probability in next 7/21/30 days
    Fire intensity (flame length, fireline intensity)
    Estimated monetary damage ($) — this can be derived by multiplying risk × housing value × exposure
    Expected area burned
    Conditional risk to structures (cRPS)

9. Additional Advanced / Satellite Features (Optional for Intro Class)

    Land Surface Temperature (LST) from MODIS
    VIIRS / MODIS Fire Radiative Power (FRP)
    Soil moisture (SMAP or modeled)
    Lightning strike density (past 7 days)
    Smoke plume detection
    Burned Area from MODIS (MCD64A1)


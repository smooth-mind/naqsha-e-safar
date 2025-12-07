"""
Feeder Bus Routes → GeoJSON + CSV for naqsha-e-safar

- Creates a 'data' folder at the project root if it doesn't exist
- Writes:
    data/feeder_sections.geojson
    data/feeder_routes_with_coords.csv
"""

import json
import time
import csv
from pathlib import Path

from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut, GeocoderServiceError

# ---------------------------------------------------------------------
# Paths: assume this file lives in src/, project root is parent folder
# ---------------------------------------------------------------------
THIS_FILE = Path(__file__).resolve()
PROJECT_ROOT = THIS_FILE.parent.parent           
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)                    # create "data" if needed

GEOJSON_PATH = DATA_DIR / "feeder_sections.geojson"
CSV_PATH = DATA_DIR / "feeder_routes_with_coords.csv"

print(f"Project root: {PROJECT_ROOT}")
print(f"Data dir:     {DATA_DIR}")

# ---------------------------------------------------------------------
# Geocoder setup
# ---------------------------------------------------------------------
geolocator = Nominatim(user_agent="naqsha-e-safar-feeder-converter")

# ---------------------------------------------------------------------
# Feeder routes data
# ---------------------------------------------------------------------
FEEDER_ROUTES = {
    "RT-03": {
        "from": "Railway Station",
        "to": "Rana Town",
        "stops": [
            "Railway Station",
            "Nawaz Sharif Hospital",
            "Sheranwala Gate",
            "Kashmiri Gate",
            "Lari Adda",
            "Lari Adda Gol Chakar",
            "Azadi Chowk",
            "Taxila Chowk",
            "Bhatti Chowk",
            "Timber Market",
            "Metro",
            "Niazi Chowk",
            "Niazi Interchange",
            "Shahdara",
            "Shahdara Lari Adda",
            "Kot Shahab-ud-Din",
            "Shahdara Railway Station",
            "Vandala Road",
            "Kashmir Park",
            "Machas Factory",
            "Barkat Town",
            "Kala Khatai Road",
            "Imamia Colony",
            "Feroz Wala",
            "rachna town",
            "college road",
            "haider road",
            "nazim road",
            "rana town",
        ]
    },
    "Route 4": {
        "from": "R.A Bazar",
        "to": "Chungi Amar Sidhu",
        "stops": [
            "R.A Bazar",
            "Nadeem Chowk",
            "Defence Morr",
            "Shareef Market",
            "Walton",
            "Qainchi",
            "Ghazi Chowk",
            "Chungi Amar Sidhu",
        ]
    },
    "RT-10": {
        "from": "Qartaba Chowk",
        "to": "Wahdat Road",
        "stops": [
            "Qartaba Chowk",
            "LOS",
            "Shama",
            "Ichra",
            "Shah Jamal",
            "Rehman pura",
            "Abpara Market",
            "Karma abad",
            "Naqsha Stop",
            "Bank stop",
            "school stop",
            "Wahdat colony stop",
            "bhekaiwal mor",
            "wahdat road",
            "science college",
            "PU examination hall",
            "raza block",
            "sikandar block",
            "karim block market",
            "musatafa town",
            "elephant link road",
            "wahdat road",
        ]
    },
    "RT-11": {
        "from": "Main Market",
        "to": "Babu Sabu",
        "stops": [
            "main markat",
            "mini markat",
            "hafeez centre",
            "liberty chowk",
            "center point",
            "kalma chowk",
            "barkat market",
            "campus pull stop",
            "sheik zaid hospital",
            "bhekewl mor",
            "wahdat road",
            "farooq hospital",
            "gulshan park",
            "dubai chowk",
            "flat shop",
            "kali kothi stop",
            "scheme mor",
            "grand battery stop",
            "chowk yateem khana",
            "city bus terminal",
            "shezan facton",
            "niazi adda bus terminal",
            "bilal daewoo stop",
            "babu sabu",
        ]
    },
    "RT-12": {
        "from": "R.A. Bazar",
        "to": "Nasir Bagh",
        "stops": [
            "R.A. Bazar",
            "PAF Market",
            "Telephone Exchange",
            "Girja Chowk",
            "Alla-ud-Din Road",
            "Afshan Chowk",
            "Rahat Bakery Stop",
            "Fortress Stadium",
            "Mian Mir Bridge",
            "GymKhana Stop",
            "Canal Bridge",
            "Aitchison College Stop",
            "Club Road",
            "PC Hotel",
            "Governor House",
            "Lahore Zoo",
            "Chairing Cross",
            "Regal Chowk",
            "GPO",
            "Anarkali Stop",
            "PU old Campus",
            "GC University",
            "Nasir Bagh",
        ]
    },
    "RT-17": {
        "from": "Gajjumata",
        "to": "Rangers Headquarters",
        "stops": [
            "Gajjumata",
            "Gajjumata Interchange",
            "Al Murtaza Associates",
            "LDA City",
            "Nishat Mills",
            "Shafiq Reso",
            "Transport Housing Society",
            "Bhuler Village",
            "Puppies",
            "Raja Bhula Pull",
            "Deo Pull",
            "Nishat Dying Mills",
            "Nishat Apparel",
            "Sora Stop",
            "Thethar Stop",
            "Karbath Stop",
            "Bankers Society",
            "Avicina Hospital",
            "Dera Chahal",
            "Ramzan Nursery",
            "Elite School",
            "PKLI-2",
            "PKLI-1",
            "School Stop Lidher",
            "Work Shop Stop",
            "Lidher",
            "Shehbaz Shareef Hospital",
            "Nawaz Shareef Interchange",
            "Heir Adda",
            "Masjid Ghousia Heir",
            "Shareef Pura Market",
            "Total Pump Heir",
            "Rangers Headquarter",
        ]
    },
    "RT-21": {
        "from": "Khaira Pull",
        "to": "Shalimar",
        "stops": [
            "Khaira Pull",
            "Sozo Water Park",
            "Jallo Park",
            "Rizwan Garden",
            "Tuls Pura",
            "Rani Pind",
            "Press Club Society",
            "Harbanspura Morr",
            "Harbanspura Bridge",
            "Harbanspura Police Station",
            "Taj Bagh",
            "Aziz Pull",
            "Canal Bank Society",
            "Fateh Garh Pull",
            "Nawan Pull",
            "Lal Pull",
            "Jaffri Pull",
            "Sunj Bazar",
            "Shahi Road / Kamal Road",
            "Mughal Pura",
            "Ramgarh",
            "Shalamar Hospital",
            "Ganda Nala",
            "Angoori Bagh Scheme",
            "Shalamar Chowk",
        ]
    },
    "RT-24": {
        "from": "Railway Station",
        "to": "Kala Shah Kaku (KSK)",
        "stops": [
            "Railway Station",
            "Nawaz Sharif Hospital",
            "Sheranwala Gate",
            "Kashmiri Gate",
            "Lari Adda",
            "Lari Adda Gol Chakar",
            "Azadi Chowk",
            "Taxila Chowk",
            "Bhatti Chowk",
            "Timber Market",
            "Metro",
            "Niazi Chowk",
            "Niazi Interchange",
            "Shahdara",
            "Shahdara Lari Adda",
            "Kot Shahab-ud-Din",
            "Shahdara Railway Station",
            "Vandala Road",
            "Kashmir Park",
            "Machas Factory",
            "Barkat Town",
            "Kala Khatai Road",
            "Imamia Colony",
            "Feroz Wala",
            "rachna town",
            "college road",
            "haider road",
            "nazim road",
            "rana town",
            "labour colony",
            "UET KSK campus",
            "sham-k-pind",
            "baoli jamada",
            "sharmo wala",
            "Kala Shah Kaku",
        ]
    },
}

# ---------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------
def geocode_location(location_name: str, retry_count: int = 3):
    """Return [lon, lat] for a stop, or [None, None] if it fails."""
    query = f"{location_name}, Lahore, Pakistan"
    for attempt in range(retry_count):
        try:
            time.sleep(1)  # be nice to the API
            loc = geolocator.geocode(query, timeout=10)
            if loc:
                return [loc.longitude, loc.latitude]
        except (GeocoderTimedOut, GeocoderServiceError) as e:
            print(f"  ⚠️  Geocoding error for '{location_name}' attempt {attempt+1}: {e}")
        time.sleep(1)
    print(f"  ⚠️  Could not geocode '{location_name}'")
    return [None, None]


def create_route_feature(route_name, route_data, route_id):
    """Build a single GeoJSON Feature for a route."""
    print(f"\n📍 Processing {route_name}...")
    coordinates = []

    for stop in route_data["stops"]:
        print(f"   {stop}")
        lon, lat = geocode_location(stop)
        if lon is not None and lat is not None:
            coordinates.append([lon, lat])

    if len(coordinates) < 2:
        print(f"   ⚠️  Not enough coordinates for {route_name}, skipping")
        return None

    length = len(coordinates) * 500  # rough estimate

    return {
        "type": "Feature",
        "geometry": {
            "type": "LineString",
            "coordinates": coordinates,
        },
        "properties": {
            "id": route_id,
            "klass": "Section",
            "length": length,
            "opening": 2013,
            "lines": [{
                "line": route_name,
                "line_url_name": f"feeder-{route_name.lower().replace(' ', '-')}",
                "system": "Lahore Feeder Bus",
            }],
        },
    }


def write_geojson():
    """Write data/feeder_sections.geojson"""
    features = []
    route_id = 40000  # Start at 40000 to distinguish from Speedo routes

    for route_name, route_data in FEEDER_ROUTES.items():
        feature = create_route_feature(route_name, route_data, route_id)
        if feature:
            features.append(feature)
            route_id += 1

    collection = {"type": "FeatureCollection", "features": features}
    with GEOJSON_PATH.open("w", encoding="utf-8") as f:
        json.dump(collection, f, indent=2, ensure_ascii=False)

    print(f"\n✅ GeoJSON written to {GEOJSON_PATH}")
    print(f"   Total routes: {len(features)}")


def write_csv():
    """Write data/feeder_routes_with_coords.csv"""
    with CSV_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "route_id", "route_name", "from", "to",
            "stop_index", "stop_name", "longitude", "latitude",
        ])

        route_id = 40000
        for route_name, route_data in FEEDER_ROUTES.items():
            print(f"\n📝 CSV: {route_name}")
            for i, stop in enumerate(route_data["stops"], start=1):
                lon, lat = geocode_location(stop)
                writer.writerow([
                    route_id,
                    route_name,
                    route_data["from"],
                    route_data["to"],
                    i,
                    stop,
                    lon,
                    lat,
                ])
            route_id += 1

    print(f"\n✅ CSV written to {CSV_PATH}")


# ---------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------
if __name__ == "__main__":
    print("=" * 60)
    print("🚌 Generating Feeder Routes GeoJSON + CSV for naqsha-e-safar")
    print("=" * 60)

    write_geojson()
    write_csv()

    print("\n" + "=" * 60)
    print("✨ All done!")
    print("=" * 60)
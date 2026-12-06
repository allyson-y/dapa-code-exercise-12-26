from fastapi import FastAPI
import requests
from .helpers import get_manifest_metadata_value

app = FastAPI()

@app.get("/manifests/{uuid}")
def get_manifest(uuid: str) -> dict:
    response = requests.get(f"https://api-collections.nypl.org/manifests/{uuid}")
    response.raise_for_status()
    return {
        "manifest": response.json(),
    }

# Returns a list of values in the manifest's metadata object for the given field
# Default "en" language for now, can add filters for language later
@app.get("/manifests/{uuid}/metadata-field/{field_name}")
def get_manifest_metadata_field(uuid: str, field_name: str) -> dict:
    response = requests.get(f"https://api-collections.nypl.org/manifests/{uuid}")
    response.raise_for_status()
    return {
        "metadata-field": field_name,
        "metadata-value": get_manifest_metadata_value(response.json(), field_name, "en")
    }

from fastapi import FastAPI, HTTPException
import requests
import logging
from uuid import UUID

from .helpers import get_manifest_metadata_value

app = FastAPI()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def fetch_manifest(uuid: UUID) -> dict:
    try:
        response = requests.get(f"https://api-collections.nypl.org/manifests/{uuid}", timeout=30)
        if response.status_code == 404:
            logger.warning("Manifest %s not found.", uuid)
            raise HTTPException(status_code=404, detail=f"Manifest {uuid} not found.")
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        logger.error("Failed to fetch manifest %s with error: %s.", uuid, e)
        raise HTTPException(status_code=500, detail=f"Failed to fetch manifest {uuid}.")

@app.get("/manifests/{uuid}")
def get_manifest(uuid: UUID) -> dict:
    return {
        "manifest": fetch_manifest(uuid),
    }

# Returns a list of values in the manifest's metadata object for the given field
# Default "en" language for now, can add filters for language later
@app.get("/manifests/{uuid}/metadata-field/{field_name:path}")
def get_manifest_metadata_field(uuid: UUID, field_name: str) -> dict:
    return {
        "metadata-field": field_name,
        "metadata-value": get_manifest_metadata_value(fetch_manifest(uuid), field_name, "en"),
    }

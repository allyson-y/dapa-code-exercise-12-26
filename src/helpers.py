import logging

logger = logging.getLogger(__name__)

# Check if field name matches label
def field_label_check(field_name: str, label: str) -> bool:
    return field_name.lower() in label.lower()

# Decode list of HTML strings
def decode_html(html_list: list[str]) -> list[str]:
    return html_list

# Returns a list of values in the manifest's metadata object for the given field
def get_manifest_metadata_value(manifest: dict, field_name: str, language: str = "en") -> str:
    print(manifest["metadata"])
    for m in manifest["metadata"]:
        for label in m["label"][language]:
            if field_label_check(field_name, label):
                return decode_html(m["value"][language])
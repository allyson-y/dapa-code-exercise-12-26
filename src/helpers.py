import logging
import re

logger = logging.getLogger(__name__)

# Lowercase, split on non-alphanumerics, and drop a trailing "s" so plurals match
def normalize(text: str) -> list[str]:
    return [word.removesuffix("s") for word in re.findall(r"[a-z0-9]+", text.lower())]

# Decode list of HTML strings later
def decode_html(html_list: list[str]) -> list[str]:
    return html_list

# Returns a list of values in the manifest's metadata object for the given field.
def get_manifest_metadata_value(manifest: dict, field_name: str, language: str = "en") -> list[str] | None:
    field_words = normalize(field_name)
    entries = [(label, normalize(label), m) for m in manifest["metadata"] for label in m["label"][language]]

    for label, label_words, m in entries:
        if label_words == field_words:
            logger.info("Field %r exactly matched label %r", field_name, label)
            return decode_html(m["value"][language])

    if len(field_words) == 1:
        for label, label_words, m in entries:
            if field_words[0] in label_words:
                logger.info("Field %r partially matched label %r", field_name, label)
                return decode_html(m["value"][language])

    logger.warning("Field %r matched no label", field_name)
    return None

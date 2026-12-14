import asyncio
from pathlib import Path
from playwright.async_api import async_playwright
import re
from datetime import datetime, date
import json

HOME_URL = "https://maps.westsuffolk.gov.uk/"
AAE_URL = "https://maps.westsuffolk.gov.uk/?action=SetAddress&UniqueId=10010691280"


def parse_bin_panel(html: str):
    """
    Extracts bin types and dates from the
    'Your next bin collection days are' panel.
    """

    anchor_match = re.search(
        r'Your next bin collection days are:(.*?<div class="atPanelData">(.*?)</div>)',
        html,
        re.S
    )

    if not anchor_match:
        print("Failed to find bin panel anchor")
        return None

    panel_html = anchor_match.group(2)

    entries = re.findall(
        r'<strong>\s*(.*?)\s*Bins:\s*</strong>\s*([^<]+)',
        panel_html,
        re.S
    )

    if not entries:
        print("Failed to find bin entries")
        return None

    results = {}

    for raw_type, raw_date in entries:

        bin_type = " ".join(raw_type.split())

        cleaned_date = (
            raw_date.replace("st", "")
                    .replace("nd", "")
                    .replace("rd", "")
                    .replace

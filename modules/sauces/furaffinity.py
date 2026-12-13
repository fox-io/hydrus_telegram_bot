import re
from urllib.parse import ParseResult

import requests

from modules.sauces import SauceModule


class FuraffinitySauce(SauceModule):
    name = 'furaffinity'
    url_patterns = [r'furaffinity\.net']

    def label_for_url(self, link: ParseResult) -> tuple[str, bool]:
        label = 'Furaffinity'

        if 'user' in link.path:
            return label, True

        fa_user_match = re.search(
            r'/(?:gallery|scraps|favorites|journals)/([^/]+)', link.path)
        if fa_user_match:
            label = f'Furaffinity ({fa_user_match.group(1)})'

        try:
            response = requests.get(link.geturl(), timeout=10)
            if "The submission you are trying to find is not in our database." in response.text:
                return label, True
        except requests.exceptions.RequestException:
            pass

        return label, False

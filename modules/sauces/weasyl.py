import re
from urllib.parse import ParseResult

from modules.sauces import SauceModule


class WeasylSauce(SauceModule):
    name = 'weasyl'
    url_patterns = [r'weasyl\.com']

    def label_for_url(self, link: ParseResult) -> tuple[str, bool]:
        match = re.search(r'/(~[^/]+)', link.path)
        if match:
            return f'Weasyl ({match.group(1)})', False
        return 'Weasyl', False

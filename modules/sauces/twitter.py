import re
from urllib.parse import ParseResult

from modules.sauces import SauceModule

_NON_USER_PATHS = frozenset((
    'i', 'search', 'explore', 'home', 'hashtag',
    'settings', 'messages', 'notifications',
))


class TwitterSauce(SauceModule):
    name = 'twitter'
    url_patterns = [r'://(?:www\.)?(x\.com|twitter\.com)']

    def label_for_url(self, link: ParseResult) -> tuple[str, bool]:
        match = re.search(r'/([^/]+?)(?:/|$)', link.path)
        if match and match.group(1) not in _NON_USER_PATHS:
            return f'Twitter/X ({match.group(1)})', False
        return 'Twitter/X', False

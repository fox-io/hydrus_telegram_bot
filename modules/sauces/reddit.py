import re
from urllib.parse import ParseResult

from modules.sauces import SauceModule


class RedditSauce(SauceModule):
    name = 'reddit'
    url_patterns = [r'reddit\.com']

    _subreddit_re = re.compile(r'/(r/[a-z0-9][_a-z0-9]{2,20})/', re.IGNORECASE)

    def label_for_url(self, link: ParseResult) -> tuple[str, bool]:
        match = self._subreddit_re.search(link.geturl())
        if match:
            return f'Reddit ({match.group(1)})', False
        return 'Reddit', False

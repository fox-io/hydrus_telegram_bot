from urllib.parse import ParseResult

from modules.sauces import SauceModule


class E621Sauce(SauceModule):
    name = 'e621'
    url_patterns = [r'e621\.net']

    def label_for_url(self, link: ParseResult) -> tuple[str, bool]:
        return 'e621', False

from urllib.parse import ParseResult

from modules.sauces import SauceModule


class PatreonSauce(SauceModule):
    name = 'patreon'
    url_patterns = [r'patreon\.com']

    def label_for_url(self, link: ParseResult) -> tuple[str, bool]:
        return 'Patreon', False

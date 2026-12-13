import re
from urllib.parse import ParseResult

import requests

from modules.sauces import SauceModule


class BlueskySauce(SauceModule):
    name = 'bluesky'
    url_patterns = [r'bsky\.app']

    def label_for_url(self, link: ParseResult) -> tuple[str, bool]:
        match = re.search(r'/profile/([^/]+)', link.path)
        if match:
            handle = match.group(1)
            if handle.startswith('did:'):
                handle = self._resolve_handle(handle) or handle
            return f'Bluesky ({handle})', False
        return 'Bluesky', False

    @staticmethod
    def _resolve_handle(did: str) -> str | None:
        try:
            resp = requests.get(
                'https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile',
                params={'actor': did}, timeout=5)
            if resp.status_code == 200:
                return resp.json().get('handle')
        except requests.exceptions.RequestException:
            pass
        return None

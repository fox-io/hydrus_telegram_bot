import importlib
import logging
import pathlib
import re
from urllib.parse import ParseResult


logger = logging.getLogger('SAU')


class SauceModule:
    """Base class for sauce link modules.

    Subclasses must set ``name`` and ``url_patterns``, and implement
    ``label_for_url``.
    """

    name: str = ''
    url_patterns: list[str] = []

    def __init__(self):
        self._compiled = [re.compile(p) for p in self.url_patterns]

    def matches(self, url: str) -> bool:
        return any(p.search(url) for p in self._compiled)

    def label_for_url(self, link: ParseResult) -> tuple[str, bool]:
        """Return (label, skip) for a URL this module handles.

        Args:
            link: A parsed URL that matched one of this module's patterns.

        Returns:
            A display label and whether the link should be omitted.
        """
        raise NotImplementedError


class SauceRegistry:
    """Discovers, loads and deduplicates sauce modules."""

    def __init__(self):
        self._modules: list[SauceModule] = []
        self._names: set[str] = set()

    def load_all(self):
        pkg_dir = pathlib.Path(__file__).parent
        for path in sorted(pkg_dir.glob('*.py')):
            if path.name.startswith('_'):
                continue
            module_name = path.stem
            mod = importlib.import_module(f'modules.sauces.{module_name}')

            for attr in dir(mod):
                obj = getattr(mod, attr)
                if (isinstance(obj, type)
                        and issubclass(obj, SauceModule)
                        and obj is not SauceModule
                        and obj.name):
                    if obj.name in self._names:
                        logger.warning(
                            f"Duplicate sauce module '{obj.name}' in "
                            f"{module_name}.py — skipped.")
                        continue
                    self._names.add(obj.name)
                    self._modules.append(obj())
                    logger.debug(f"Loaded sauce module: {obj.name}")

        logger.info(f"Loaded {len(self._modules)} sauce module(s): "
                     f"{', '.join(m.name for m in self._modules)}")

    def find(self, url: str) -> SauceModule | None:
        for mod in self._modules:
            if mod.matches(url):
                return mod
        return None

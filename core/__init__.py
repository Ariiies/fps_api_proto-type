from .config import settings
from .security import validate_api_key, api_key_header
from .decorators import ensure_clean_text
from .logger import configure_logging

__all__ = ["settings", "validate_api_key", "api_key_header", "ensure_clean_text", "configure_logging"]

"""
Usually the files __init__py are empty, but in this case we use it to
expose the main components of the core module for easier imports elsewhere.

if this file werwe empty, we would have to import like this:
from core.config import settings
from core.security import validate_api_key, api_key_header

With this __init__.py file, we can do:
from core import settings, validate_api_key, api_key_header
"""
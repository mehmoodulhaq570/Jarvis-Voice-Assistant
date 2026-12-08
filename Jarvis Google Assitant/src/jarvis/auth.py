"""Password check for the GUI version."""
import hmac

from . import config
from .speech import say


def check_password(attempt):
    """Return True if `attempt` matches JARVIS_PASSWORD."""
    expected = config.ACCESS_PASSWORD
    if expected and hmac.compare_digest(str(attempt), expected):
        say("Access Granted")
        return True
    say("Access Not Granted")
    return False

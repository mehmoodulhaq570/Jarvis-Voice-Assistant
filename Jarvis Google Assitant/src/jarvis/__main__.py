"""Run with `python -m jarvis` (voice only) or `python -m jarvis --gui`."""
import sys

if "--gui" in sys.argv[1:]:
    from .gui import run
else:
    from .main import run

run()

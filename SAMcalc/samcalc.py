"""Short import and command name for the independent version 4 calculator."""
if __package__:
    from .samcalc_v4_3 import *
    from .samcalc_v4_3 import __version__
else:
    from samcalc_v4_3 import *
    from samcalc_v4_3 import __version__

if __name__ == "__main__":
    raise SystemExit(main())

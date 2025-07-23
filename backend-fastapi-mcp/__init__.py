# __init__.py (place in each agents/… folder)

import pkgutil
import importlib

# Dynamically import all modules in this package
__all__ = []
for loader, module_name, is_pkg in pkgutil.iter_modules(__path__):
    # Import the module
    module = importlib.import_module(f"{__name__}.{module_name}")
    # Expose module in __all__
    __all__.append(module_name)

    # Optionally, import all public names from each module into the package namespace
    for attr in getattr(module, "__all__", []):
        globals()[attr] = getattr(module, attr)

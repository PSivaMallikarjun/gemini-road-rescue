# __init__.py (place in each agents/… folder)

import pkgutil
import importlib

# Dynamically import all modules in this package
for loader, module_name, is_pkg in pkgutil.iter_modules(__path__):
    # Import the module
    module = importlib.import_module(f"{__name__}.{module_name}")
    # Expose all public symbols from the module
    for attr in getattr(module, "__all__", []):
        globals()[attr] = getattr(module, attr)

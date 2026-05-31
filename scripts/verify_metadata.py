"""Run quick verification checks:
1. Import backend.base and backend.models
2. Print Base.metadata.table names
3. Verify backend package imports
"""
import sys
import importlib

print('PYTHON:', sys.executable)

try:
    import backend.base as base_mod
    print('Imported backend.base')
except Exception as e:
    print('Failed to import backend.base:', repr(e))
    raise

try:
    import backend.models as models_mod
    print('Imported backend.models')
except Exception as e:
    print('Failed to import backend.models:', repr(e))
    raise

Base = base_mod.Base
print('Tables registered in Base.metadata:', list(Base.metadata.tables.keys()))

# Try importing backend package
try:
    import backend
    print('Imported backend package')
    print('backend exports:', getattr(backend, '__all__', None))
except Exception as e:
    print('Failed to import backend package:', repr(e))
    raise

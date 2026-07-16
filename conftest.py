"""Root conftest — make test/helpers/ and scripts/ importable.

`test/` → so `import helpers.llm_judge` works.
`scripts/` → so unit tests can `import geo_visibility` / `import geo_perplexity`.
"""
import os
import sys

ROOT = os.path.dirname(__file__)
for sub in ("test", "scripts"):
    path = os.path.join(ROOT, sub)
    if path not in sys.path:
        sys.path.insert(0, path)

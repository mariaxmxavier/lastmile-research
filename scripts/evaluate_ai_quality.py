#!/usr/bin/env python3
"""Backward-compatible facade for the provisional AI evaluator."""

from __future__ import annotations

import sys
from pathlib import Path

_REPOSITORY_ROOT = str(Path(__file__).resolve().parents[1])
if _REPOSITORY_ROOT not in sys.path:
    sys.path.insert(0, _REPOSITORY_ROOT)

from scripts.ai_evaluation import evaluator as _evaluator

# Preserve names historically imported from this script while keeping the
# implementation and its globals in the package module.
globals().update(
    {
        name: getattr(_evaluator, name)
        for name in dir(_evaluator)
        if not name.startswith("__")
    }
)

if __name__ == "__main__":
    sys.exit(main())

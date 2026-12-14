# lastmile-research

Research and benchmark repository for LastMile. All dataset records are synthetic test data unless a file says otherwise.

## Index

- **Dataset**: [`dataset/README.md`](dataset/README.md) describes the functional dataset (market evidence, courier activity, destinations, courier reports, AI evaluation) and how to validate it. Validator: `scripts/validate_dataset.py`.
- **Research briefs**: [`docs/last30days/README.md`](docs/last30days/README.md) and the per-question reports under `docs/last30days/briefs/`.
- **Product docs**: [`docs/product/`](docs/product/), starting with [`prd.md`](docs/product/prd.md) and [`datasets.md`](docs/product/datasets.md).
- **AI evaluation**: [`docs/ai-evaluation/provisional-results.md`](docs/ai-evaluation/provisional-results.md).
- **Presentation handoff**: [`docs/presentation/handoff.md`](docs/presentation/handoff.md).
## Running the tests

The dataset validator needs only the Python standard library. The test suite needs the packages in [`requirements.txt`](requirements.txt).

```powershell
uv run --python 3.13 --with "langgraph>=1,<2" --with "jsonschema>=4,<5" --with requests --with deepeval python -m unittest discover -s tests
```

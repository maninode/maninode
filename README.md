# maninode

<!-- [![PyPI](https://img.shields.io/pypi/v/maninode.svg)](https://pypi.org/project/maninode/)
[![Python versions](https://img.shields.io/pypi/pyversions/maninode.svg)](https://pypi.org/project/maninode/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) -->

Placeholder package for [ManiNode](https://maninode.ai). This release reserves the
name on PyPI; meaningful functionality will arrive in future versions.

## Install

Library only:

```bash
pip install maninode
```

With the CLI:

```bash
pip install "maninode[cli]"
```

## Usage

```bash
maninode --version
python -m maninode
```

## Development

This project uses [uv](https://docs.astral.sh/uv/) for environment and dependency
management.

```bash
uv sync --all-extras        # install deps incl. dev group
uv run pytest               # run tests
uv run ruff check .         # lint
uv run ruff format .        # format
uv run mypy                 # type-check
uv build                    # build sdist + wheel
```

## Security

See [SECURITY.md](SECURITY.md) for how to report vulnerabilities.

## License

MIT — see [LICENSE](LICENSE).

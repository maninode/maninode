from click.testing import CliRunner

from maninode import __version__
from maninode.cli import main


def test_version() -> None:
    assert __version__ == "0.0.1"


def test_cli_runs() -> None:
    result = CliRunner().invoke(main, [])
    assert result.exit_code == 0
    assert "maninode" in result.output


def test_cli_version_flag() -> None:
    result = CliRunner().invoke(main, ["--version"])
    assert result.exit_code == 0
    assert __version__ in result.output

"""Print the actual wheel and imported code alongside pytest's report."""
import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform
import sys
import zipfile


def pytest_report_header():
    import click.core
    import kedro.framework.cli.cli as cli

    dist = importlib.metadata.distribution("click")
    digest = json.loads(dist.read_text("direct_url.json"))["archive_info"]["hashes"]["sha256"]
    core = Path(click.core.__file__).resolve()
    assert core == dist.locate_file("click/core.py").resolve()
    assert Path(cli.__file__).resolve() == Path("kedro/framework/cli/cli.py").resolve()
    archive = Path("/inputs/change.whl")
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == digest
    with zipfile.ZipFile(archive) as wheel:
        for name in wheel.namelist():
            if name.startswith("click/") and name.endswith(".py"):
                assert dist.locate_file(name).read_bytes() == wheel.read(name)
    deps = sorted((d.name, d.version) for d in importlib.metadata.distributions()
                  if d.name.lower() != "click")
    return [
        f"{platform.machine()} Python {sys.version.split()[0]} Click {dist.version} wheel sha256={digest}",
        f"{core} sha256={hashlib.sha256(core.read_bytes()).hexdigest()}",
        f"Kedro CLI {cli.__file__}",
        f"Non-Click distributions sha256={hashlib.sha256(json.dumps(deps).encode()).hexdigest()}",
        f"requirements.txt sha256={hashlib.sha256(Path('requirements.txt').read_bytes()).hexdigest()}",
    ]

# Kedro CLI tests for Click

[Commitkin](https://www.commitkin.com) runs this focused historical replay against
[Click #3818 in a dedicated producer](https://github.com/commitkin/demo-click-kedro).
Neither project sponsors this demo. No upstream workflows run here.

The Kedro source, CLI test modules, parent fixtures and starter are unchanged from
[0c01507b](https://github.com/kedro-org/kedro/tree/0c01507b41c8350fd3b794f092e2d59184322275).
The two tests cover an invocation outside a project and a missing pipeline.
[Kedro #5847](https://github.com/kedro-org/kedro/pull/5847) reports 61 failures.
This demo only exercises these two.

```sh
python -m pytest -vv --tb=short tests/framework/cli/test_cli.py::TestKedroCLI::test_kedro_run_no_project tests/framework/cli/test_registry.py::TestRegistryDescribeCommand::test_registered_pipeline_not_found
```

Run in Commitkin's offline runner. The added root conftest.py reports the installed wheel,
checks its Python files against /inputs/change.whl and verifies the imported source paths.
The hashed Linux x86-64 Python 3.14 lock was reconstructed for these tests, without
telemetry, the full development extras or the suite-wide coverage configuration.
It includes flit-core 3.12.0 for the original Click build backend and Click 8.5.0 as a
registry baseline. The runner replaces that pin with each freshly built wheel.
The control replaces only kedro/framework/cli/{cli,utils}.py with the files from
[c3233c80](https://github.com/kedro-org/kedro/commit/c3233c80ca15f659a87e7b85ef7fd1c30aaa8d70).

# Click and Kedro replay

The [demo PR](https://github.com/commitkin/demo-click-kedro/pull/1) replays
[Click #3818](https://github.com/pallets/click/pull/3818). The demo base d8b6cbea69eb
packages 08a7bc6d2a2a, the parent of fc518e41218b. Head 52236a85dc65 applies that
entire diff. The only change under src is click/core.py. GitHub’s test merge
d03defca9ef7 has the head tree. In the original Click repository, the same core.py
patch landed as 00f257bb8e71 relative to first parent b47c0529e991.

* [Production comparison](commitkin.log) — the two original Kedro tests passed on the base.
  Each of two fresh installs of the proposed wheel lost the missing-project hint
  and printed NoneType: None for an unknown pipeline.
* [Separate local control](candidate-with-fix.log) — we unpacked consumer 731366d892fd
  and replaced only the two CLI files from [Kedro's fix](https://github.com/kedro-org/kedro/pull/5847).
  Both tests passed. Compare the installed, artifact, dependencies and core.py hashes
  to the candidate in the production log. The wheel was rebuilt locally, byte for byte.
* [Separate PyPI comparison](releases.log) — both tests passed on the released Click 8.5.0
  and failed on 8.5.1. The two source builds both retain the version 8.5.0 from their
  own manifests. The deferred show call is absent in the 8.5.0 release.

The GitHub workflow uses the pinned Linux amd64 image in this repository.
The runner downloads the locked wheels, builds Click offline with flit-core 3.12.0
and installs that artifact over the registry pin in a new virtual environment per attempt.
Build input timestamps are fixed to make the compressed wheels reproducible.
The added root conftest.py checks the imported code against the installed distribution
and the wheel. The CLI modules and original test files under tests/ come from Kedro
0c01507b41c8. See the root README for the exact pytest command and scope.

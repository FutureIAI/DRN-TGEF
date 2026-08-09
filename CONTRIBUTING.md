# Contributing

Contributions that improve the released interfaces, validation, tests, and
documentation are welcome. Before opening a pull request:

1. keep changes within the public boundary in `docs/IP_BOUNDARY.md`;
2. do not add datasets, checkpoints, fitted states, private manifests, internal
   paths, expert assets, or unreviewed third-party code;
3. add or update data-free tests for behavioral changes;
4. run `python -m unittest discover -s tests -v`;
5. explain whether the change affects the manuscript-facing contract.

Requests for withheld implementations or private data cannot be handled through
the public issue tracker.

# Public release scope

This repository is intentionally released at the interface and evidence-fusion
level. The scope was selected to make the manuscript terminology, contracts,
and disclosed TG-DREF rule inspectable without publishing unapproved numerical
kernels, expert assets, private data, or internal provenance.

## Verified for this release

- Final manuscript names are used throughout the public API.
- TG-DREF matches the paper-disclosed topology-gated fusion contract.
- CCNS-CFTRS and CF-PSEA are represented as typed interfaces only.
- Unit tests are deterministic, CPU-only, and independent of project data.
- No datasets, checkpoints, fitted states, private manifests, or internal logs
  are distributed.
- Absolute paths, user names, hosts, credentials, and large binary artifacts
  are excluded from the release.
- Apache-2.0 applies to the files included in this repository.

## Deliberately outside this release

- Full numerical reproduction of manuscript tables.
- Exact CCNS-CFTRS fitting, calibration, and scoring kernels.
- Exact CF-PSEA operators, calibration kernel, expert rules, prompts, and
  knowledge-compilation assets.
- Dataset adapters and frozen split manifests not cleared for distribution.
- Third-party baseline implementations and their artifacts.

The absence of these assets is a release boundary, not an invitation to infer
or reconstruct unpublished implementation details.

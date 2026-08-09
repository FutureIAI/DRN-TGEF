# Data preparation boundary

Datasets are not distributed by this repository. Users must obtain them from
their original providers and comply with the corresponding terms. Dataset
adapters or manifests released separately must provide source links, license
notes, and checksums where permitted.

Public preparation code must:

1. accept dataset roots through configuration rather than absolute paths;
2. keep training-normal fitting separate from evaluation;
3. emit file-level and sample-level manifests without exposing private hosts;
4. document condition mappings, sensor groups, windowing, and fixed transforms;
5. avoid serializing raw industrial signals into the source repository.

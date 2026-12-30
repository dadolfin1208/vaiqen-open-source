# VAIQEN Open Source

**Verified Adaptive Intelligence — Quorum Evolutionary Networks**

VAIQEN is an early-stage research and engineering initiative exploring reliable, accessible computing and AI. This repository is the public home for independently developed community utilities, reproducibility examples, and documentation that can be shared without disclosing VAIQEN's private technology.

## Explore AI resources

Browse our [public AI resource discovery guide](AI-RESOURCES.md) or visit the [VAIQEN Model Hub](https://models.vaiqen.com/discover/?utm_source=github&utm_medium=referral&utm_campaign=organic_growth) for daily discoveries, free compute resources, original publisher links and the weekly Knowledge Digest.

## Available now

### Artifact Check

A small, offline Python command-line utility that calculates a file's SHA-256 digest or verifies it against an expected digest. It helps developers check whether a downloaded artifact matches a trusted published checksum. It does not establish authorship, authenticity, or safety on its own.

Requires Python 3.9 or newer. No third-party packages, account, server, or network connection are required.

```sh
python3 tools/artifact_check.py path/to/file
python3 tools/artifact_check.py path/to/file --expect YOUR_64_CHARACTER_SHA256
python3 -m unittest discover -s tests -v
```

Replace the example path and digest with your own. Obtain expected digests through a trusted channel. Exit codes: 0 = success (or match); 1 = mismatch; 2 = invalid arguments or file error.

## Community roadmap

- Lightweight tools for reproducible computing and artifact integrity.
- Small, standalone examples and documented interfaces with synthetic data.
- Community contributions and testing resources.
- Explore ways to make computing resources more accessible to independent developers and underserved startups, including a proposed 5 million compute-credit initiative subject to funding and availability.

This is an initial public release; adoption, integrations, and compute-credit availability are not being claimed.

## Public/private boundary

Only original, intentionally approved public material belongs here. VAIQEN's internal implementations, private repositories, operational configuration, credentials, unpublished research and production data remain outside this project. This repository is not a distribution of the VAIQEN core platform.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

Website: https://www.vaiqen.com

## License

Apache License 2.0. See [LICENSE](LICENSE). The license applies to material intentionally released in this repository; it does not grant access to or rights in VAIQEN's unreleased technology.

# copr-clean

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python](https://img.shields.io/badge/python-3.6%2B-blue)
![Version](https://img.shields.io/badge/version-1.0.3-green)
![Platform](https://img.shields.io/badge/platform-Fedora%20%7C%20RPM--based-lightgrey)

A lightweight command-line tool for Fedora and other RPM-based systems that audits your enabled [Fedora COPR](https://copr.fedorainfracloud.org/) repositories, detects projects that no longer exist upstream, and safely removes the orphaned packages and stale `.repo` files they leave behind.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Safety Guarantees](#safety-guarantees)
- [Requirements](#requirements)
- [Project Status](#project-status)
- [License](#license)

---

## Overview

When a COPR maintainer deletes, renames, or abandons a project, the matching `.repo` file stays in `/etc/yum.repos.d/` and its packages stay installed. Over time this causes `404` metadata errors during `dnf upgrade` and leaves unmaintained software on your system.

`copr-clean` checks each local COPR repository against the live COPR API v3 and walks you through an interactive cleanup.

## Features

- **Live API validation:** checks every COPR entry in `/etc/yum.repos.d/` against the COPR API v3, including both user and `@group` namespaces.
- **Exact package origin tracking:** uses `dnf repoquery` (`%{from_repo}`) to find installed RPMs that came from a dead COPR project, avoiding false positives from official Fedora repositories.
- **Ordered cleanup:** offers to remove orphaned packages first, and deletes the `.repo` file only after package removal succeeds.
- **Multi-repo file protection:** a `.repo` file containing both `ACTIVE` and `BROKEN` sections is flagged and never deleted automatically.
- **No external dependencies:** uses only the Python 3 standard library and the system DNF/RPM tooling.

## Installation

### From Fedora COPR (recommended)

```bash
sudo dnf copr enable gowt85/copr-clean
sudo dnf install copr-clean
```

### From source

```bash
git clone https://github.com/Gowthaman585/copr-clean.git
cd copr-clean
pip install .
```

## Usage

### Audit (read-only)

Run without `sudo` to scan your COPR repositories and see their upstream status. Nothing on your system is modified.

```bash
copr-clean
```

### Interactive cleanup

Run with `sudo` to remove packages from broken repositories and delete the dead `.repo` files.

```bash
sudo copr-clean
```

### Example output

```text
Checking 2 COPR entries against live Fedora API...

[ACTIVE] dejan/lazygit
[BROKEN] fakeuser/dead-project -> File: /etc/yum.repos.d/_copr:copr.fedorainfracloud.org:fakeuser:dead-project.repo

Found 1 fully broken repository file(s).
Delete installed package 'dead-package'? [y/N]: y
[SUCCESS] Package removed.
Delete broken repo file '/etc/yum.repos.d/_copr:copr.fedorainfracloud.org:fakeuser:dead-project.repo'? [y/N]: y
[SUCCESS] repofile removed /etc/yum.repos.d/_copr:copr.fedorainfracloud.org:fakeuser:dead-project.repo
```

## How It Works

1. **Discovery:** scans `/etc/yum.repos.d/` for COPR repository definitions and extracts the `(owner, project)` pair from each `baseurl`.
2. **Verification:** queries `https://copr.fedorainfracloud.org/api_3/project` and interprets the response:

   | Response | Result |
   |---|---|
   | `200 OK` | `ACTIVE` |
   | `404 Not Found` | `BROKEN` |
   | Timeout, DNS failure, or other HTTP status | Reported as an error; the repository is **not** marked broken |

3. **Package resolution:** maps installed packages to their source repository with:

   ```bash
   dnf repoquery --installed --qf '%{name}|%{from_repo}\n'
   ```

4. **Remediation:** asks for explicit `y/N` confirmation for every package and every `.repo` file. If a package removal is skipped or fails, deletion of its `.repo` file is automatically aborted.

## Safety Guarantees

- Read-only by default when run without `sudo`.
- Every removal requires an explicit confirmation; the default answer is **No**.
- Network or API errors never cause a repository to be treated as broken.
- `.repo` files with mixed `ACTIVE` and `BROKEN` entries are protected from deletion.
- A `.repo` file is never deleted unless its dependent packages were removed successfully.

## Requirements

- Fedora, or another RPM-based distribution using DNF and `/etc/yum.repos.d/`
- Python 3.6 or newer

## Project Status

`copr-clean` is a stable MVP (**v1.0.3**), and active feature development is currently paused.

**Known limitations**

- Only repositories hosted on `copr.fedorainfracloud.org` are supported.
- Removed `.repo` files and uninstalled packages are **not backed up**. Review each prompt carefully before confirming.

## License

Released under the MIT License. See [LICENSE](LICENSE) for details.

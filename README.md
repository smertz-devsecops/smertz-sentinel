
# SMERTZ Sentinel

**Linux Security Monitoring & System Health Platform**

**Status:** Early Development

**Version:** 0.1.0

**Methodology:** BUILD → BREAK → SECURE → AUTOMATE

## Overview

SMERTZ Sentinel is a security-first Linux monitoring project designed to identify security-relevant activity, detect configuration changes, monitor system health, and preserve operational history.

Stage 1 targets a single Ubuntu host, SMERTZ-LAB. Multi-host monitoring is planned for a later stage.

The project emphasizes Python development, Linux administration, secure architecture, automated testing, and practical DevSecOps engineering.

## Current Implementation

The initial development increment includes:

- Installable Python package using a `src` layout.
- SSH authentication message classifier.
- Detection of failed password authentication.
- Detection of successful password and public-key authentication.
- Rejection of unrelated authentication messages.
- Automated tests using pytest.
- Isolated Python development environment.

**Current limitations:** SSH classification uses simple string matching. Live journal collection, event persistence, alerts, and deployment are not implemented yet.

## Planned Capabilities

- SSH authentication event collection and analysis.
- SSH configuration integrity monitoring.
- UFW firewall status and network exposure checks.
- Configurable security alerts.
- CPU, memory, disk usage, and uptime monitoring.
- SQLite historical event and metric storage.
- Authenticated, read-only FastAPI endpoints.
- systemd-managed collection and Dockerized API deployment.
- GitHub Actions CI and automated security checks.
- Encrypted AWS S3 backups and Terraform infrastructure.

## Architecture

The planned Stage 1 architecture separates data collection from data access:

1. A host-native Python collector gathers system and security information.
2. SQLite stores events, metrics, and alerts.
3. A Dockerized FastAPI service provides authenticated, read-only access.
4. API access is restricted to the host loopback interface and reached remotely through an SSH tunnel.

The collector will own database writes. The API will use read-only access.

## Development Setup

Requires Python 3.11 or later.

```bash
git clone git@github-smertz-devsecops:smertz-devsecops/smertz-sentinel.git
cd smertz-sentinel

python3 -m venv .venv
source .venv/bin/activate

python -m pip install -e ".[dev]"
```

The clone command uses a locally configured SSH host alias. Other developers should use their own GitHub authentication configuration.

## Running Tests

```bash
python -m pytest -v
```

Current test coverage focuses on SSH message classification. Additional testing will be introduced as new features are implemented.

## Development Roadmap

- **M0 — Foundation:** Python environment, packaging, initial SSH classifier, tests, and repository setup.
- **M1 — SSH Monitoring:** Authentication parsing, live collection, and persistence.
- **M2 — Security Detection:** Firewall checks, network exposure, configuration integrity, and alerts.
- **M3 — System Monitoring & API:** Health metrics, FastAPI, Docker, and systemd deployment.
- **M4 — DevSecOps & Cloud:** CI hardening, encrypted backups, AWS, and Terraform.
- **M5 — Release:** Integration testing, security review, documentation, and verified v1.0 release.

## Security

Sentinel is under active development and is not yet suitable for production monitoring.

Credentials, environment secrets, runtime databases, and Terraform state must not be committed to version control.

Security controls and deployment claims will be verified through testing before release.

# sonarqube-ci-tp

Small Python project used to practise CI with SonarQube.

## Project structure

```
sonarqube-ci-tp/
├── src/
│   ├── __init__.py
│   └── calculator.py
├── tests/
│   └── test_calculator.py
├── requirements.txt
├── .gitignore
├── README.md
├── sonar-project.properties
└── .github/workflows/ci.yml
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run the tests

```bash
pytest --cov=src --cov-report=xml --cov-report=term-missing
```

## SonarQube analysis

`sonar-project.properties` defines the project key, sources, tests and the
coverage report path. Adjust `sonar.projectKey` (and add
`sonar.organization` / `sonar.host.url` if needed) to match your SonarQube
or SonarCloud project.

The GitHub Actions workflow in `.github/workflows/ci.yml` installs the
dependencies, runs the tests with coverage and triggers a Sonar scan. It
expects these repository secrets:

- `SONAR_TOKEN` — Sonar authentication token
- `SONAR_HOST_URL` — SonarQube server URL (not needed for SonarCloud)

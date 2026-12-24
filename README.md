![Asset Classification Labeling Auditor banner](assets/banner.png)

# Asset Classification Labeling Auditor

Audits an information asset register for classification coverage: unlabeled assets, sensitive data classified too low, missing owners and overdue classification reviews, mapped to ISO 27001 information classification controls.

![Cyber Legends logo](assets/cyber-legends-logo.png)

**Cyber Legends** - Imagin The Possibility - https://cyberlegends.org - info@cyberlegends.org
Author: Sajid Hussain Raza, Co-founder and Director, Cyber Legends, Lahore.
Domain: GRC | Topics: `asset-classification` `grc` `data-protection` `iso27001` `governance` `python`

## Sample output chart

![Sample chart](assets/chart.png)

## Quick start

No dependencies. Python 3.9+.

```bash
git clone https://github.com/sajidhussainraza/asset-classification-labeling-auditor.git
cd asset-classification-labeling-auditor
python3 src/asset_classification_labeling_auditor/cli.py --demo
python3 src/asset_classification_labeling_auditor/cli.py examples/sample.json --output report.json
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Input format

See `examples/sample.json`. The CLI accepts a JSON file in that shape and prints a JSON report. Use `--output report.json` to save it for audit evidence or GRC tooling.

## Standards mapping

- **ISO/IEC 27001:2022 A.5.9 / A.5.12 / A.5.13** - Asset inventory, classification and labelling
- **NIST SP 800-53 RA-2 / CM-8** - Security categorization and component inventory
- **CIS Controls v8 1 / 2 / 3** - Asset and data protection

Full table: [docs/standards-mapping.md](docs/standards-mapping.md)

## Why this exists

Security, GRC and audit teams repeat this analysis in spreadsheets before every assessment. This tool makes it repeatable, testable and evidence-friendly: same input, same output, every time.

## Responsible use

Use only on systems and data you own or are authorized to assess. This tool performs no scanning and makes no network calls. Outputs support professional judgement; they do not replace a certified auditor, assessor or legal advice.

## License

MIT - see [LICENSE](LICENSE). Security reports: [SECURITY.md](SECURITY.md).

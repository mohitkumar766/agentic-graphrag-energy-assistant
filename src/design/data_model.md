# Data Model

## Processed Document JSON Schema

{
  "summary": "",
  "document_type": "",
  "incident_type": "",

  "entities": {

    "assets": [],
    "locations": [],
    "vendors": [],
    "operators": [],
    "incidents": [],
    "risk_levels": []

  },

  "root_causes": [],
  "contributing_causes": [],
  "recommendations": [],
  "compliance_findings": []
}

---

# Graph Schema

## Node Types

Asset

Location

Vendor

Operator

Incident

RiskLevel

---

## Relationships

Asset
│
├── HAD_INCIDENT
│
├── LOCATED_AT
│
├── HAS_RISK_LEVEL
│
└── OPERATED_BY

Incident
│
└── INVOLVED_VENDOR
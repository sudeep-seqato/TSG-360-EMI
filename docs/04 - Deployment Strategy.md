# TSG 360 EMI — Deployment Strategy
**Prepared by:** SEQATO Software Solutions
**Document Type:** Development Partner Proposal — Section 4 of 10

---

## Overview

The TSG 360 EMI platform demands a deployment strategy that prioritises zero-downtime releases, instant rollback capability, and full auditability of every change — particularly for PS25/12 compliance modules where a deployment failure could interrupt daily safeguarding reconciliations or FCA reporting. The strategy below is designed to be cloud-agnostic, regulation-aware, and fully automated up to controlled approval gates.

---

## Infrastructure Approach — Cloud-Agnostic via Kubernetes

All platform services are containerised using **Docker** and orchestrated via **Kubernetes**, making the platform deployable on any major cloud provider (AWS EKS, Azure AKS, Google GKE) or on-premise infrastructure without architectural changes.

This approach gives TSG:
- **No vendor lock-in** — the platform can be migrated between cloud providers without re-engineering
- **Consistent environments** — identical container images are promoted through Dev → SIT → UAT → Production, eliminating "works on my machine" failures
- **Independent scaling** — each module (reconciliation, onboarding, risk scoring) scales horizontally based on its own load, not the platform as a whole
- **Infrastructure as Code (IaC)** — all infrastructure defined in Terraform and Helm charts, version-controlled alongside application code, fully reproducible

---

## Deployment Approach — Risk-Tiered per Module

Different modules carry different levels of risk. The deployment model reflects this.

### PS25/12 Compliance Modules — Blue-Green Deployment
*(Daily Reconciliation, Safeguarding Predictor, FCA Reporting, Audit Pack Generation)*

Two identical production environments run in parallel — **Blue** (live) and **Green** (new release). When a new version is ready:
1. Green environment is deployed and fully health-checked
2. Traffic is switched from Blue to Green in a single, instant cutover
3. Blue remains live for a defined rollback window (minimum 30 minutes)
4. If any post-deployment health check fails, traffic is switched back to Blue automatically within 60 seconds

This ensures that the daily safeguarding reconciliation or an FCA return is never interrupted by a deployment.

### All Other Modules — Canary Deployment
*(Onboarding, Wallet Risk Detection, Merchant Risk Analyser, Governance Hub, Upsell Analytics)*

New versions are released gradually:
1. 5% of traffic routed to the new version initially
2. Key metrics monitored for 15 minutes (error rate, latency, business event counts)
3. If metrics are healthy, traffic increases to 25% → 50% → 100% over a defined window
4. If any metric breaches threshold at any stage, traffic is automatically rolled back to the previous version

---

## CI/CD Pipeline — Gated Automation

```
Code Commit
    ↓
Automated Build & Unit Tests           ← fails here = blocked from merge
    ↓
Automated Integration Tests            ← fails here = blocked from merge
    ↓
Automated Deploy to DEV
    ↓
Automated Functional Tests (DEV)
    ↓
Automated Deploy to SIT
    ↓
Automated SIT Test Suite
    ↓
[MANUAL GATE] TSG UAT Entry Approval   ← human sign-off required
    ↓
Deploy to UAT
    ↓
UAT (TSG-led)
    ↓
[MANUAL GATE] TSG Production Approval  ← human sign-off required
    ↓
Deploy to Production (Blue-Green or Canary per module)
    ↓
Automated Post-Deploy Health Checks
    ↓
Auto-Rollback if health checks fail within 5 minutes
```

**Tooling:** GitHub Actions (CI/CD orchestration), ArgoCD (Kubernetes GitOps delivery), Helm (release packaging)

---

## Environment Strategy

| Environment | Purpose | Data | Access |
|---|---|---|---|
| Development | Active development, feature branches | Synthetic test data | SEQATO Dev team |
| SIT | End-to-end system integration testing | Masked production-like data | SEQATO QA team |
| UAT | Business acceptance testing | TSG-provided test data | TSG + SEQATO support |
| Production | Live platform | Real customer data | Restricted, audited access only |

All environments are provisioned identically via IaC — the only difference is data, access controls, and scale configuration.

---

## Post-Deployment Monitoring

Every production deployment is automatically monitored for 30 minutes post-release:

- **Health checks:** All service readiness and liveness probes must pass
- **Error rate:** API error rate must remain below 0.1% (auto-rollback trigger if breached)
- **Latency:** P95 response times monitored against baseline (alert if >20% degradation)
- **Business events:** Key business counters (reconciliation runs started, transactions processed) monitored to confirm normal operation
- **Alerting:** PagerDuty / equivalent on-call alerting for any post-deployment anomaly

---

## Disaster Recovery

| Metric | Target |
|---|---|
| Recovery Time Objective (RTO) | < 1 hour for PS25/12 modules; < 4 hours for all other modules |
| Recovery Point Objective (RPO) | < 15 minutes (continuous database replication to standby) |
| Database backups | Automated daily backups retained for 90 days; point-in-time recovery enabled |
| DR testing | Full DR failover test conducted every 6 months; results documented for FCA audit |

---

*This document is part of SEQATO Software Solutions' Development Partner Proposal for TSG 360 EMI.*
*Submission Deadline: 30th March 2026, 9:00am CET*

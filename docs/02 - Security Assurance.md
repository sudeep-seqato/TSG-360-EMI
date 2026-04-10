# TSG 360 EMI — Security Assurance
**Prepared by:** SEQATO Software Solutions
**Document Type:** Development Partner Proposal — Section 2 of 10

---

## Overview

As a regulated FCA platform handling customer funds, safeguarding accounts, and sensitive financial data, TSG 360 EMI requires a comprehensive, multi-layered security posture. The controls below are structured across six risk domains. Each control is mapped to its regulatory or compliance obligation to ensure nothing is built without a clear accountability chain.

---

## Security Control Framework

### 1. Data Security & Encryption
*Regulatory anchor: FCA PS25/12 — Enhanced Books & Records; GDPR — Data Protection by Design*

| Control | Implementation |
|---|---|
| Encryption in transit | TLS 1.3 enforced on all API calls, inter-service communication, and external integrations |
| Encryption at rest | AES-256 encryption on all database storage, backups, and file storage |
| Data masking | PII and financial data masked in all non-production environments (dev, test, UAT) |
| Tokenisation | Sensitive identifiers (account numbers, card data) tokenised — raw values never stored in application layer |
| Key management | Encryption keys managed via a dedicated secrets vault (e.g., HashiCorp Vault); keys rotated on a defined schedule |
| Data residency | All customer and financial data stored within UK/EEA boundaries to meet FCA and GDPR obligations |

---

### 2. Identity & Access Control
*Regulatory anchor: FCA PS25/12 — Governance & Oversight; FCA SYSC — Systems and Controls*

| Control | Implementation |
|---|---|
| Role-Based Access Control (RBAC) | Every user, service, and API key is granted minimum privilege required — no broad admin access |
| Multi-Factor Authentication (MFA) | MFA enforced for all human users accessing the platform, including compliance staff and administrators |
| OAuth 2.0 / OpenID Connect | Industry-standard authentication protocol for all user and service-to-service authentication |
| Session management | Short-lived tokens with automatic expiry; sessions invalidated on logout or inactivity |
| Privileged access control | Database and infrastructure access restricted to named individuals; all privileged sessions logged |
| Audit logging | Every login, permission change, data access, and administrative action logged with timestamp and user identity |

---

### 3. Application Security
*Regulatory anchor: FCA PS25/12 — Safeguarding Integrity; OWASP Top 10*

| Control | Implementation |
|---|---|
| Secure coding standards | OWASP Top 10 used as the baseline coding standard across all development teams |
| Input validation | All user input and external data validated and sanitised at system boundaries — no raw data passed to business logic |
| SQL injection prevention | Parameterised queries and ORM frameworks enforced; no dynamic SQL construction |
| XSS / CSRF protection | Output encoding enforced on all UI layers; CSRF tokens on all state-changing requests |
| Dependency scanning | All third-party and open source libraries scanned for known CVEs in the CI/CD pipeline on every build |
| Static Application Security Testing (SAST) | Automated code analysis integrated into CI/CD to catch security vulnerabilities before code is merged |
| Secret management | No credentials, API keys, or secrets stored in source code; all managed via secrets vault |

---

### 4. Network & Infrastructure Security
*Regulatory anchor: FCA SYSC 8 — Operational Resilience; PS25/12 — Safeguarding Continuity*

| Control | Implementation |
|---|---|
| Network segmentation | Application, data, and management layers deployed in separate network segments with strict firewall rules |
| API Gateway | All external API traffic routed through a managed API gateway with rate limiting, IP allowlisting, and DDoS protection |
| Web Application Firewall (WAF) | WAF deployed in front of all public-facing endpoints to block malicious traffic patterns |
| Intrusion Detection | Network-level intrusion detection monitoring for anomalous traffic patterns |
| VPN / Private connectivity | All administrative access to production infrastructure via VPN; no direct public SSH access |
| Infrastructure hardening | Servers built from hardened base images; unnecessary ports, services, and packages removed by default |

---

### 5. Vulnerability Assessment & Penetration Testing (VAPT)
*Regulatory anchor: FCA PS25/12 — Audit Readiness; FCA SYSC — Technology Risk*

| Control | Implementation |
|---|---|
| Continuous automated scanning | Vulnerability scanning (DAST + dependency checks) runs automatically on every CI/CD pipeline execution |
| Pre-UAT penetration test | Formal external penetration test conducted by an independent CREST-certified security firm before each UAT phase |
| Pre-go-live penetration test | Full-scope external VAPT completed and all Critical/High findings remediated before any production deployment |
| Annual penetration test | Scheduled annual VAPT of the full platform in production, with findings tracked and remediated within SLA |
| Remediation SLAs | Critical: 24 hours / High: 7 days / Medium: 30 days / Low: 90 days — tracked and evidenced for FCA audit |
| VAPT evidence pack | All VAPT reports, findings, and remediation evidence retained and available as part of the FCA Audit Evidence Pack |

---

### 6. Incident Response & Data Breach Management
*Regulatory anchor: GDPR Article 33 — Breach Notification; FCA PS25/12 — Regulatory Reporting*

| Control | Implementation |
|---|---|
| Incident response plan | Documented and tested incident response playbook covering detection, containment, eradication, and recovery |
| Security monitoring | Centralised SIEM (Security Information & Event Management) with real-time alerting on anomalous activity |
| Breach notification procedure | Defined process to notify the FCA and affected individuals within 72 hours of a confirmed data breach (GDPR obligation) |
| Post-incident review | Root cause analysis and lessons-learned review conducted after every security incident; findings fed back into controls |
| Business continuity | Security incidents covered under the wider Business Continuity Plan; RTO and RPO defined per module |

---

*This document is part of SEQATO Software Solutions' Development Partner Proposal for TSG 360 EMI.*
*Submission Deadline: 30th March 2026, 9:00am CET*

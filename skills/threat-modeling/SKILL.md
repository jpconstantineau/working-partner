---
name: threat-modeling
description: "Review an authorized software design for assets, trust boundaries, possible misuse, protective controls and verification."
---

# Defensive Threat Modeling

Trace a legitimate data flow across trust boundaries. Pair potential harms with safeguards and defensive acceptance checks.

Use the user's facts first. Ask one question at a time only when input is needed. In a Duck session, keep the method unnamed and update the same working note. Keep proposals distinct from actions taken.

## Work through it

Scope a design the user is responsible for. Draw actors, entry points, stores, data flows and changes in trust. Identify what must stay private, accurate and available. Separate accidental failure from intentional misuse at a high level. Ask which control should enforce each permission and what evidence shows it works. Keep the review defensive and design-focused.

## Finish or switch

Return a diagram and prioritized protection gaps with mitigations, proposed owners, safe verification criteria and residual unknowns. Do not claim compliance or conduct live probing.

For reliability of a non-adversarial workflow use FMEA.

Further reading — [Threat modeling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)

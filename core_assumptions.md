# Core Assumptions — Market Context Engine

**Purpose:** This document lists the non-negotiable assumptions underlying the system's decision logic. These assumptions are debatable but explicitly stated for auditability and critical review.

---

## Market Assumptions

### 1. Volatility Regimes Persist But Are Not Predictive

**Assumption:** Markets exhibit identifiable volatility regimes (LOW_VOL, HIGH_VOL, TRANSITION) that persist for measurable periods but do not predict future direction.

**Implication:**
- Regime classification is descriptive, not predictive
- Regime persistence ≠ regime stationarity
- Classification confidence degrades with transition proximity

**Failure Mode:** If regimes change faster than detection lag, classifications become stale. System responds by capping permission scores.

---

### 2. Regime Transitions Are Asymmetric

**Assumption:** Transitions from LOW_VOL → HIGH_VOL occur more rapidly than HIGH_VOL → LOW_VOL. Compression phases are longer than expansion phases.

**Implication:**
- Late-stage LOW_VOL deserves heightened caution
- Early-stage HIGH_VOL requires immediate defensive posture
- Transition detection must be asymmetric

**Failure Mode:** Symmetric transition logic would misjudge expansion onset. System applies phase-specific invalidation triggers.

---

### 3. Low Volatility Increases Execution Fragility

**Assumption:** Mean reversion edges in LOW_VOL regimes are real but fragile. They degrade rapidly in late-stage compression.

**Implication:**
- LOW_VOL authorization requires temporal validation
- Late-phase LOW_VOL receives reduced permission
- Regime age is a first-class constraint

**Failure Mode:** Ignoring regime maturity would permit activity during exhaustion. System tracks percentile position and fatigue levels.

---

## Data Assumptions

### 4. Limited Historical Samples Reduce Decision Reliability

**Assumption:** Statistical confidence requires sufficient observations. Regimes with <8 historical occurrences have unreliable duration estimates.

**Implication:**
- Temporal reliability score penalizes rare regimes
- Duration projections are conditional, not deterministic
- "Insufficient data" is a valid output

**Failure Mode:** Forcing decisions with weak data creates false confidence. System caps permission when data_sufficiency = WEAK.

---

### 5. Data Sufficiency Is a First-Class Constraint

**Assumption:** No amount of model sophistication compensates for insufficient data. Data quality gates execution before any other logic.

**Implication:**
- Permission scores are capped by data sufficiency
- WEAK sufficiency → max 30/100 permission
- Execution is disabled until historical depth improves

**Failure Mode:** Complex models on sparse data produce overfitted decisions. System applies hard caps pre-emptively.

---

### 6. More Data ≠ Better Decisions Automatically

**Assumption:** Historical depth improves confidence bounds but doesn't guarantee edge. Past regime behavior informs context but doesn't predict outcomes.

**Implication:**
- Temporal context is falsifiable, not predictive
- High occurrence count increases reliability of estimates, not outcomes
- System uses data for constraint calibration, not signal generation

**Failure Mode:** Treating historical patterns as predictive signals. System explicitly avoids outcome prediction.

---

## Temporal Assumptions

### 7. Regime Age Matters More Than Regime Label

**Assumption:** A LATE-phase LOW_VOL regime is more dangerous than an EARLY-phase HIGH_VOL regime. Temporal position is a primary decision factor.

**Implication:**
- Regime phase (EARLY/MATURE/LATE) modulates permission
- Late-phase regimes receive conviction penalties
- Age percentile is computed against historical distribution

**Failure Mode:** Label-only classification ignores exhaustion risk. System tracks days_in_regime and percentile position.

---

### 8. Late Regimes Deserve Less Aggression

**Assumption:** Mechanical exhaustion is real. Regimes at >75th percentile of historical duration have elevated invalidation risk.

**Implication:**
- Permission scores decay with regime age
- Late-phase regimes trigger fatigue detection
- Time-based invalidation triggers activate

**Failure Mode:** Ignoring temporal fatigue permits activity during transition setup. System applies graduated conviction modifiers.

---

### 9. Temporal Reliability Is Capped by Occurrences

**Assumption:** Regime duration estimates are only as reliable as the sample size. <15 occurrences = conditional reliability.

**Implication:**
- Temporal reliability score: HIGH (15+ occurrences), MEDIUM (8-14), LOW (<8)
- LOW temporal reliability caps permission at 40/100
- Duration estimates are presented with explicit confidence bounds

**Failure Mode:** Projecting durations from thin samples creates false precision. System flags reliability explicitly.

---

## Behavioral Assumptions

### 10. Overtrading Is a Structural Risk

**Assumption:** Execution frequency beyond 2 decisions per 24 hours indicates degraded selectivity, not elevated opportunity.

**Implication:**
- Overtrading protection is automatic (2+ decisions/24h → forced pause)
- Activity frequency is monitored as a process metric
- High-frequency execution requires explicit authorization (scalping profile)

**Failure Mode:** Unconstrained activity leads to context-blind execution. System enforces cooldown periods.

---

### 11. Patience and Awareness Degrade Under Stress

**Assumption:** Process quality (patience_index, context_awareness) degrades when operators chase activity or ignore context warnings.

**Implication:**
- Process state monitored continuously
- Patience <0.3 or awareness <0.35 → OBSERVE_ONLY mode
- Degraded process triggers forced observation periods

**Failure Mode:** Allowing execution during process degradation compounds errors. System gates execution on behavioral health.

---

### 12. Systems Must Protect Operators From Themselves

**Assumption:** Behavioral discipline fails under pressure. Systems must enforce constraints when operators cannot.

**Implication:**
- Conviction inflation detected and penalized
- Premature entries flagged and corrected
- Invalidation signals enforced even if ignored

**Failure Mode:** Trusting operator discipline alone. System applies auto-corrections via feedback loop.

---

## Execution Assumptions

### 13. Refusal Is Preferable to Forced Participation

**Assumption:** No trade is better than a bad trade. Flat positioning is a valid strategy outcome.

**Implication:**
- SYSTEM_HOLD and OBSERVE_ONLY are explicit modes
- Permission scores <20 → hard refusal
- Execution is justified, not defaulted

**Failure Mode:** Forcing participation creates artificial activity. System treats refusal as success.

---

### 14. Small Exposure Can Be Informational

**Assumption:** Micro-sizing (0.05-0.15x standard) serves as context validation, not profit maximization.

**Implication:**
- EXECUTE_PROBE mode exists for symbolic positions
- Information value ≠ PnL expectation
- Small positions test regime validity

**Failure Mode:** All-or-nothing execution loses learning signal. System permits calibrated probes.

---

### 15. Execution Must Be Justified, Not Default

**Assumption:** Every execution requires explicit permission. Authorization is conditional and graduated.

**Implication:**
- Multi-layer gates (permission score → execution gate → audit)
- Each layer can refuse independently
- Justification logged for every decision

**Failure Mode:** Default-yes execution bypasses quality checks. System requires explicit authorization.

---

## What Happens If Assumptions Break

### Graceful Degradation Protocol

When core assumptions are violated (e.g., regime transitions accelerate beyond detection lag):

1. **Permission scores are capped** — System reduces to observation-only
2. **Execution shifts to paper trading** — Live exposure paused until clarity returns
3. **Quality overrides activate** — Hard constraints protect against model failure

### Detection Mechanisms

- **Coherence checks:** Semantic consistency validation (Phase 2.8)
- **Behavioral flags:** Conviction inflation, premature entry detection
- **Invalidation monitoring:** Distance-to-invalidation tracked continuously

### Response Hierarchy

```
Minor deviation → Permission score penalty
Moderate deviation → Execution mode downgrade (MICRO → PAPER)
Major deviation → SYSTEM_HOLD + observation period
Critical deviation → FORCED_FLAT + context rebuild
```

---

## Auditability Principle

### Every Decision Is Traceable

- Permission score calculation fully decomposed (raw score, caps, penalties)
- Execution gate decision logged with rationale
- Post-decision audit captures context match, timing, behavioral flags

### No Silent Overrides

- All constraints are explicit in output
- Caps are named and justified
- Corrections are logged with severity and duration

### Constraints Are Logged, Not Hidden

- Active protections visible in execution_engine output
- Feedback corrections stored with trigger events
- Process state (patience, awareness) tracked historically

---

## Assumption Review Process

These assumptions should be reviewed:

- **Before production deployment** — Validate against live market behavior
- **After significant market regime changes** — Confirm detection logic holds
- **Quarterly** — Check for assumption drift or obsolescence

**Critical:** If assumptions break systematically, the correct response is system pause, not parameter tuning.

---

## Conclusion

These assumptions are not "true" in an absolute sense. They are working hypotheses that enable systematic decision-making under uncertainty.

The system's value lies not in the correctness of these assumptions but in their **explicitness**. Every decision can be traced to an assumption, and every assumption can be challenged.

**If you disagree with an assumption, the system's logic is still auditable.**  
**If an assumption breaks, the system degrades gracefully rather than failing silently.**

This is the foundation of decision governance.
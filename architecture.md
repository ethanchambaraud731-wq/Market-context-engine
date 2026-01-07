================================================================================
MARKET CONTEXT ENGINE v3.0 — ARCHITECTURE FLOW
Decision Governance Pipeline
================================================================================

┌─────────────────────────────────────────────────────────────────────────┐
│                          📊 MARKET DATA INPUT                           │
│                  (Historical Price, Volume, Volatility)                 │
└────────────────────────────────┬────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│  ███ PHASE 2 — MARKET CONTEXT ENGINE ███                                │
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │ 2.1 Regime Detection                                             │   │
│  │  → Volatility classification (HIGH_VOL / LOW_VOL / TRANSITION)   │   │
│  │  → Z-score calculation & confidence bounds                       │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │ 2.2 Temporal Context                                             │   │
│  │  → Regime age & life-cycle (EARLY / MATURE / LATE)               │   │
│  │  → Historical support (occurrence profiling)                     │   │
│  │  → Exhaustion signals & invalidation triggers                    │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │ 2.3 Quality Assessment                                           │   │
│  │  → Data sufficiency (STRONG / MODERATE / WEAK)                   │   │
│  │  → Temporal reliability (HIGH / MEDIUM / LOW)                    │   │
│  │  → False transition rate & stability index                       │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  OUTPUT: Market Context with Confidence Bounds                          │
│          + Quality Metrics + Invalidation Map                           │
└────────────────────────────────┬────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│  ███ PHASE 3 — PERMISSION-TO-ACT LAYER ███                              │
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │ 3.1 Pre-Flight Checks (Hard Gates)                               │   │
│  │  → Quality score < 40 → REFUSAL                                  │   │
│  │  → Weak data + Low temporal reliability → REFUSAL                │   │
│  │  → Trading activity restricted by system → REFUSAL               │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │ 3.2 Permission Score Calculation (0-100)                         │   │
│  │  → Base score from context quality                               │   │
│  │  → Penalties (regime phase, fatigue, transition risk)            │   │
│  │  → CAPS applied (data sufficiency, temporal reliability)         │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │ 3.3 Desk Mode Assignment                                         │   │
│  │  → SYSTEM_HOLD (0-20):   No activity                             │   │
│  │  → MICRO (21-40):        Observation + paper only                │   │
│  │  → REDUCED (41-60):      Live at 0.5x                            │   │
│  │  → STANDARD (61-80):     Full authorization                      │   │
│  │  → AGGRESSIVE (81-100):  Enhanced parameters (rare)              │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  OUTPUT: Permission Score + Desk Mode + Active Constraints              │
│          + Risk Multiplier + Rationale                                  │
└────────────────────────────────┬────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│  ███ PHASE 4 — EXECUTION GOVERNANCE ENGINE ███                          │
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │ 4.1 Execution Gate (Multi-Layer Protection)                      │   │
│  │  → Permission score validation                                   │   │
│  │  → Process state check (patience, awareness)                     │   │
│  │  → Overtrading detection (2+ decisions/24h → pause)              │   │
│  │  → Invalidation risk gate (>70% → refusal)                       │   │
│  │  → Late regime + high fatigue → observe only                     │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │ 4.2 Execution Mode Determination                                 │   │
│  │  → EXECUTE_MICRO:  0.15x sizing, 1 trade/session, tight stops    │   │
│  │  → EXECUTE_PROBE:  0.05x sizing, symbolic position               │   │
│  │  → PAPER_STRICT:   Paper trading with full audit                 │   │
│  │  → OBSERVE_ONLY:   Analysis only, no execution                   │   │
│  │  → SYSTEM_REFUSAL: Hard stop on all activity                     │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │ 4.3 Execution Constraints                                        │   │
│  │  → Sizing multiplier (0.0 - 1.2x)                                │   │
│  │  → Max trades per session                                        │   │
│  │  → Stop tightness adjustment                                     │   │
│  │  → Exposure cap                                                  │   │
│  │  → Time in force (SESSION_ONLY)                                  │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  OUTPUT: Execution Decision + Constraints + Authorization Status        │
└────────────────────────────────┬────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│  ███ POST-DECISION AUDIT & FEEDBACK LOOP ███                            │
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │ Outcome-Agnostic Audit (Process, Not PnL)                        │   │
│  │  → Decision quality scoring                                      │   │
│  │  → Context match evaluation                                      │   │
│  │  → Caps & prohibitions compliance                                │   │
│  │  → Timing vs regime assessment                                   │   │
│  │  → Behavioral flag detection                                     │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │ Behavioral Protections                                           │   │
│  │  → Overtrading score monitoring                                  │   │
│  │  → Conviction inflation detection                                │   │
│  │  → Patience index tracking                                       │   │
│  │  → Premature entry flagging                                      │   │
│  │  → Invalidation signal compliance                                │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │ Auto-Correction System                                           │   │
│  │  → Forced observation periods                                    │   │
│  │  → Confidence caps                                               │   │
│  │  → Sizing penalties                                              │   │
│  │  → Cooldown enforcement                                          │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  OUTPUT: Audit Report + Corrections + Process Health Metrics            │
└────────────────────────────────┬────────────────────────────────────────┘
                                 │
                                 ▼
                    ┌────────────────────────────┐
                    │   EXECUTION DECISION       │
                    │   (Authorized / Refused)   │
                    │   + Full Audit Trail       │
                    └────────────────────────────┘

================================================================================
KEY PRINCIPLES
================================================================================

1. REFUSAL IS EXPLICIT
   → System refuses more than it allows
   → "No trade" is a valid outcome

2. MULTI-LAYER PROTECTION
   → Each phase can independently refuse
   → Permission ≠ Guarantee of execution

3. GRADUATED AUTHORIZATION
   → Not binary (yes/no)
   → Scaled from OBSERVE → PAPER → MICRO → STANDARD

4. OUTCOME-AGNOSTIC
   → Decisions judged on process, not PnL
   → Quality metrics independent of results

5. FALSIFIABLE
   → Every decision has invalidation conditions
   → Context reliability explicitly bounded

6. BEHAVIORAL DISCIPLINE
   → System protects operators from themselves
   → Auto-corrections enforce process quality

================================================================================
DATA FLOW SUMMARY
================================================================================

Market Data
    ↓
Context Detection (Phase 2)
    ↓
Quality Assessment (Phase 2)
    ↓
Permission Calculation (Phase 3)
    ↓
Hard Gates Check (Phase 3)
    ↓
Desk Mode Assignment (Phase 3)
    ↓
Execution Gate (Phase 4)
    ↓
Execution Mode Selection (Phase 4)
    ↓
Constraint Application (Phase 4)
    ↓
Decision Output
    ↓
Post-Decision Audit (Phase 4)
    ↓
Feedback Corrections (Phase 4)
    ↓
Process State Update
    ↓
(Loop back to Context Detection)

================================================================================
DECISION OUTCOMES
================================================================================

AUTHORIZED EXECUTION:
  ✓ EXECUTE_MICRO   → Live trading, minimal sizing (0.15x)
  ✓ EXECUTE_PROBE   → Symbolic position (0.05x)
  ✓ PAPER_STRICT    → Paper trading with audit

REFUSED EXECUTION:
  ✗ OBSERVE_ONLY    → Analysis permitted, execution disabled
  ✗ SYSTEM_REFUSAL  → Hard stop, no activity

Each outcome includes:
  → Full rationale
  → Active constraints
  → Invalidation conditions
  → Audit trail

================================================================================
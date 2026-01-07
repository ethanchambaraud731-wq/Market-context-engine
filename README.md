# Market Context Engine — Decision Intelligence Framework

**A volatility-aware decision governance system that determines when execution is permitted, constrained, or refused.**

---

## Disclaimer

This is **not a trading strategy**. This system makes no alpha claims. It is a process-first, outcome-agnostic framework designed to enforce decision discipline under market uncertainty.

---

## Problem Statement

Most trading losses don't come from bad strategies—they come from:

- **Trading the wrong regime** (mean reversion in expansion, breakouts in compression)
- **Trading when context quality is insufficient** (low confidence, weak historical support)
- **Trading despite invalidation signals** (late-stage regime, mechanical exhaustion)

Volatility is not a signal. It's a constraint on execution feasibility. This system treats context quality as a prerequisite, not an input.

---

## System Philosophy

The core principles that define this framework:

- **Context precedes execution** — No decision without regime clarity
- **Permission precedes conviction** — Authorization is graduated, not binary
- **Refusal is an explicit outcome** — The system refuses more than it allows
- **Constraints are signals, not limitations** — Caps protect against structural errors

This is desk-level thinking, not backtest optimization.

---

## Architecture Overview

```
Market Data
   ↓
Phase 2 — Market Context Engine
   (Regime detection, temporal depth, quality assessment)
   ↓
Phase 3 — Permission-to-Act Layer
   (Permission score calculation, desk mode assignment)
   ↓
Phase 4 — Execution Governance Engine
   (Execution gate, behavioral protections, audit)
   ↓
Post-Decision Audit & Feedback Loop
```

---

## Phase Breakdown

### Phase 2 — Market Context Engine

**Input:** Historical price/volatility data, context memory  
**Decision:** Regime classification (HIGH_VOL / LOW_VOL / TRANSITION), temporal reliability assessment  
**Output:** Market state with confidence bounds, regime maturity, invalidation triggers

- Volatility regime detection with z-score classification
- Temporal context: regime age, historical support, exhaustion signals
- Quality scoring: data sufficiency, temporal reliability, false transition rate

### Phase 3 — Permission-to-Act Layer

**Input:** Market context, temporal analysis, quality metrics  
**Decision:** Permission score (0-100), desk mode assignment  
**Output:** Authorization level with explicit constraints

- **Graduated permission model:** Not "yes/no" but scaled authorization
- **Hard caps:** Data sufficiency, temporal reliability, quality thresholds
- **Desk modes:**
  - `SYSTEM_HOLD` (0-20): No activity authorized
  - `MICRO` (21-40): Observation + paper trading only
  - `REDUCED` (41-60): Live trading at 0.5x standard parameters
  - `STANDARD` (61-80): Full authorization
  - `AGGRESSIVE` (81-100): Enhanced parameters (rare)

### Phase 4 — Execution Governance Engine

**Input:** Permission output, process state, recent decisions  
**Decision:** Final execution authorization with mode-specific constraints  
**Output:** Execution decision with audit trail and corrections

- **Execution modes:**
  - `EXECUTE_MICRO`: 0.15x sizing, 1 trade/session, tight stops
  - `EXECUTE_PROBE`: 0.05x sizing, symbolic position for context validation
  - `PAPER_STRICT`: Paper trading with full audit
  - `OBSERVE_ONLY`: Analysis permitted, execution disabled
  - `SYSTEM_REFUSAL`: Hard stop on all activity
  
- **Behavioral protections:**
  - Overtrading detection (2+ decisions in 24h → forced pause)
  - Process state monitoring (patience index, context awareness)
  - Invalidation risk gates (>70% probability → refusal)
  
- **Outcome-agnostic audit:**
  - Decision quality scored independently of PnL
  - Behavioral flags tracked (conviction inflation, premature entry, cap violations)
  - Auto-corrections applied (forced pauses, confidence caps, sizing penalties)

---

## Example Outputs

### Example 1: System Refusal (Insufficient Context)

```
Permission Score: 18/100 (capped)
Desk Mode: SYSTEM_HOLD
Execution Status: FORBIDDEN

Rationale: Data sufficiency WEAK → cap @ 30
           Quality critically low (35) → cap @ 20
           Permission below critical threshold

Active Constraints:
- NO_EXECUTION
- OBSERVATION_ONLY

Operator Message:
  System hold: Insufficient context quality for any execution.
  Context insufficient for execution - require historical depth.
```

**Why this matters:** The system explicitly refuses to participate when quality is insufficient. This is not caution—it's discipline.

### Example 2: MICRO Execution (Conditional Authorization)

```
Permission Score: 65/100
Desk Mode: STANDARD
Execution Status: LIVE_REDUCED (0.5x)

Execution Mode: EXECUTE_MICRO
- Sizing Multiplier: 0.15x
- Max Trades: 1/session
- Stop Tightness: 1.5x standard

Rationale: Context solid enough for minimal live exposure.
           MICRO mode: Context solid enough for minimal live exposure.

Post-Decision Audit:
- Decision Quality: GOOD
- Context Match: 72%
- Caps Respected: ✓
- Timing: OPTIMAL
```

**Why this matters:** Authorization is graduated. The system permits exposure but constrains sizing, frequency, and risk. This is calibrated permission, not blanket approval.

---

## What This Project Demonstrates

- **Deep understanding of volatility regimes** — Classification is temporal, not just statistical
- **Risk-first execution logic** — Refusal is a legitimate output
- **Process discipline under uncertainty** — Constraints compound, permission is earned
- **Desk-grade decision framing** — Outcome-agnostic, audit-first, falsifiable
- **Behavioral self-awareness** — The system protects operators from themselves

---

## What This Project Is NOT

- **Not an automated trading bot** — This is a governance framework, not a signal generator
- **Not a signal generator** — No directional predictions, no alpha claims
- **Not a PnL optimizer** — Decisions are judged on process quality, not outcomes
- **Not backtest-driven** — Built for live uncertainty, not historical fit

---

## Technical Stack

- **Python 3.9+**
- **Core Libraries:** NumPy, Pandas, yfinance
- **Framework:** Flask (API layer), dataclasses (type safety)
- **Storage:** JSON-based persistence (context memory, feedback corrections)

---

## Extensions & Roadmap

**Phase 5-6 skipped intentionally.** This project ends at execution governance because:
- PnL optimization is strategy-specific
- Position management depends on portfolio context
- True alpha requires domain expertise beyond this framework

**Possible extensions:**
- Real-time monitoring dashboard (Phase 4 audit visualization)
- Multi-asset regime correlation analysis
- Learning-based parameter tuning (with extreme caution)

---

## Installation & Usage

### Quick Start

```bash
# Clone repository
git clone <repository-url>
cd market-context-engine

# Install dependencies
pip install -r requirements.txt

# Run API server (default: localhost:5004)
python api.py
```

### API Endpoints

- `GET /` — Dashboard with full analysis
- `GET /api/analyze?ticker=SPY` — Analyze specific ticker
- `GET /api/health` — System health check

### Example API Response

```json
{
  "decision_posture": {
    "mode": "RANGE_MEAN_REVERSION",
    "conviction": "MODERATE",
    "execution_aggressiveness": 0.5,
    "permission_score": 65,
    "desk_mode": "STANDARD",
    "action_allowed": true
  },
  "execution_engine": {
    "execution_authorization": {
      "authorized": true,
      "execution_mode": "EXECUTE_MICRO",
      "live_allowed": false,
      "paper_allowed": true
    },
    "execution_constraints": {
      "sizing_multiplier": 0.15,
      "max_trades": 1,
      "stop_tightness": 1.5
    }
  }
}
```

---

## License

MIT License - See LICENSE file for details.

---

## Author

Built as a demonstration of decision governance principles in systematic trading.

**Contact:** [Your contact information]

---

## Final Note

This system is designed to say "no" more often than "yes." That's not a limitation—it's the point.

If you're looking for a system that always finds a trade, this isn't it.  
If you're looking for a system that refuses to trade when context is weak, this is exactly it.
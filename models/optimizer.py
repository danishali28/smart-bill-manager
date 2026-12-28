from dataclasses import dataclass, field

ESSENTIAL_PRIORITY = 10   # is level ya us se upar wale expenses kabhi cut nahi hote (Bill = 10)


@dataclass
class OptimizationResult:
    """Optimizer ka jawab ek jagah. UI sirf isko dikhata hai."""
    budget: float
    total: float                                  # abhi ka pending total
    cuts: list = field(default_factory=list)      # cut karne wale (pehla = sabse kam zaroori)
    kept: list = field(default_factory=list)      # jo rakhne hain
    saved: float = 0.0
    new_total: float = 0.0
    feasible: bool = True                         # kya budget ke andar aa gaye?
    shortfall: float = 0.0                        # budget se abhi bhi kitna zyada

    @property
    def needs_cuts(self):
        return self.total > self.budget


class Optimizer:
    """Greedy savings optimizer.

    Idea: jab tak total budget se zyada hai, sabse kam zaroori expense pehle cut karo.
    Zaroori (Bill, priority 10) ko kabhi cut nahi karte.
    Barabar importance ho to bada amount pehle cut hota hai (kam cuts me zyada bachat).
    Aakhir me ek cleanup pass: agar koi cut ab zaroori nahi raha to usse wapas rakh lo.
    """

    def suggest_cuts(self, expenses, budget):
        budget = self._check_budget(budget)
        pending = [e for e in expenses if not e.paid]
        total = sum(e.amount for e in pending)

        # polymorphism: har object apni get_priority() khud batata hai, isinstance ki zaroorat nahi
        cuttable = [e for e in pending if e.get_priority() < ESSENTIAL_PRIORITY]
        order = sorted(cuttable, key=lambda e: (e.get_priority(), -e.amount))

        cuts, remaining = [], total
        for item in order:                       # greedy step
            if remaining <= budget:
                break
            cuts.append(item)
            remaining -= item.amount

        for item in reversed(list(cuts)):        # cleanup: zyada zaroori ko pehle wapas rakho
            if remaining + item.amount <= budget:
                cuts.remove(item)
                remaining += item.amount

        cut_ids = {e.expense_id for e in cuts}
        kept = sorted((e for e in pending if e.expense_id not in cut_ids), key=lambda e: e.due_date)
        return OptimizationResult(
            budget=budget,
            total=total,
            cuts=cuts,
            kept=kept,
            saved=sum(e.amount for e in cuts),
            new_total=remaining,
            feasible=remaining <= budget,
            shortfall=max(0.0, remaining - budget),
        )

    @staticmethod
    def _check_budget(budget):
        try:
            budget = float(budget)
        except (TypeError, ValueError):
            raise ValueError("Budget ek number hona chahiye.") from None
        if budget < 0:
            raise ValueError("Budget negative nahi ho sakta.")
        return budget
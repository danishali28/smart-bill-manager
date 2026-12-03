class Optimizer:
    """Greedy optimizer: cut lowest priority items first."""

    def suggest_cuts(self, expenses, budget):
        total = sum(e.amount for e in expenses)
        cut_list = []
        for e in sorted(expenses, key=lambda x: x.get_priority()):
            if total <= budget:
                break
            cut_list.append(e)
            total -= e.amount
        return cut_list
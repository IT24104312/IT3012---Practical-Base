# logic_engine.py

class KnowledgeBase:
    """
    Declarative Knowledge Base for storing Facts (percepts/states) 
    and Rules (Horn Clauses).
    """

    def __init__(self):
        self.facts = set()   # Store unique string facts (e.g., "TargetVisible")
        self.rules = []      # Store rules as Tuples: ([list_of_premises], "conclusion_string")

    def tell_fact(self, fact_string: str):
        """Adds a fact string to the knowledge base."""
        self.facts.add(fact_string)

    def tell_rule(self, premise_list: list, conclusion_string: str):
        """Adds a Horn Clause rule (premises -> conclusion) to the knowledge base."""
        self.rules.append((list(premise_list), conclusion_string))

    def clear_facts(self):
        """Clears all stored facts from the knowledge base."""
        self.facts.clear()

    def forward_chain(self):
        """
        Data-Driven Forward Chaining algorithm:
        Repeatedly applies Modus Ponens on rules until no new facts are deduced.
        """
        new_facts_added = True
        while new_facts_added:
            new_facts_added = False
            for premises, conclusion in self.rules:
                if conclusion not in self.facts:
                    # Modus Ponens Check
                    if all(premise in self.facts for premise in premises):
                        self.facts.add(conclusion)
                        new_facts_added = True


facts = [
    "fever",
    "cough",
    "headache"
]

rules = [
    {
        "if": ["fever", "cough"],
        "then": {"illness": "flu"}
    },
    {
        "if": ["illness", "flu"],
        "then": {"advice": "rest"}
    },
    {
        "if": ["headache"],
        "then": {"illness": "migraine"}
    }
]

def forward_chain(facts, rules):
    facts = set(facts)
    derived_facts = {}
    new_fact_added = True

    while new_fact_added:
        new_fact_added = False
        for rule in rules:
            if all(condition in facts for condition in rule["if"]):
                for key, value in rule["then"].items():
                    if key not in derived_facts:
                        derived_facts[key] = value
                        facts.add(value)
                        print(f"Rule applied: {rule['if']} → added {key} = {value}")
                        new_fact_added = True
    return list(facts), derived_facts

facts, derived = forward_chain(facts, rules)

print("\nFinal facts:", facts)
print("Derived facts:", derived)

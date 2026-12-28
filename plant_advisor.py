# Name       : Farhat Ullah
# Roll No    : 48
# Department : Data Science, 5th Semester
# University : University of Malakand
# Instructor : Eng. Saddam Hussain
# Task No    : 48
# Task       : Expert System - Plant Disease Advisor

# Knowledge base 1: (required symptoms, conclusion)
DIAGNOSIS_RULES = [
    (("dry_soil", "yellow_leaves"), "water_shortage"),
    (("wet_soil", "yellow_leaves"), "root_rot"),
    (("brown_spots",), "fungal_infection"),
]

# Knowledge base 2: conclusion -> advice
ADVICE_RULES = {
    "water_shortage": "water the plant daily",
    "root_rot": "reduce watering",
    "fungal_infection": "use fungicide",
}


def infer(symptoms):
    """Forward chaining: keep firing rules until no new fact is found.

    Returns a list of (conditions, conclusion, advice), which is the explanation.
    """
    facts = set(symptoms)  # everything known to be true
    explanations = []
    changed = True
    while changed:
        changed = False
        for conditions, conclusion in DIAGNOSIS_RULES:
            # A rule fires if all its conditions are facts and it is not used yet
            if set(conditions) <= facts and conclusion not in facts:
                facts.add(conclusion)
                explanations.append((conditions, conclusion, ADVICE_RULES[conclusion]))
                changed = True
    return explanations


def diagnose(symptoms):
    """Print the symptoms, then the advice with the rule that produced it."""
    print(f"Symptoms: {sorted(symptoms)}")
    results = infer(symptoms)
    for conditions, conclusion, advice in results:
        reason = " and ".join(conditions)
        print(f" Because {reason} -> {conclusion} -> advice: {advice}")
    if not results:
        print(" No rule matched, so no advice can be given.")


if __name__ == "__main__":
    print("--- Given test cases ---")
    diagnose({"yellow_leaves", "wet_soil"})
    diagnose({"brown_spots", "yellow_leaves", "dry_soil"})

    print("\n--- My own test cases ---")
    diagnose({"brown_spots", "wet_soil"})
    diagnose({"yellow_leaves"})  # soil condition unknown: no rule can fire

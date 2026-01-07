from z3 import Solver, sat, Bool, Or, If, Implies, And

solver = Solver()
REGION_CONSTRAINT = "EU"
PRICE_UP_TO_CONSTRAINT = 100
AVAILABILITY_FROM_CONSTRAINT = 0.95


providers_api = [
    {"name": "AWS", "region": "EU", "price": 120, "availability": 0.999},
    {"name": "GCP", "region": "US", "price": 80, "availability": 0.99},
    {"name": "Azure", "region": "EU", "price": 90, "availability": 0.95},
    {"name": "DO", "region": "EU", "price": 90, "availability": 0.95},
]

selected = {p["name"]: Bool(p["name"]) for p in providers_api}

solver.add(Or(*selected.values()))
solver.add(sum([If(x, 1, 0) for x in selected.values()]) == 1)

for p in providers_api:
    name = p["name"]
    solver.add(
        Implies(
            selected[name],
            And(
                p["region"] == REGION_CONSTRAINT,
                p["price"] <= PRICE_UP_TO_CONSTRAINT,
                p["availability"] >= AVAILABILITY_FROM_CONSTRAINT
            )
        )
    )


if solver.check() == sat:
    print(solver.model())
else:
    print("Unsat")

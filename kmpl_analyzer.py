def calculate_true_kmpl(total_run_km: float, total_fuel_l: float) -> float | None:
    if total_fuel_l <= 0:
        return None
    return total_run_km / total_fuel_l


def main() -> None:
    drivers = {
        "Driver A": {
            "run": 3433 + 2057 + 2503,
            "fuel": 945.32 + 584.78 + 690.69,
            "trips": 35,
            "accidents": 0,
            "vehicle": "tanker",
            "route": "long",
        },
        "Driver B": {
            "run": 3850 + 2458 + 2821,
            "fuel": 1093.73 + 687.58 + 810.37,
            "trips": 37,
            "accidents": 1,
            "vehicle": "tanker",
            "route": "long",
        },
        "Driver C": {
            "run": 2132 + 1234 + 1954,
            "fuel": 646.57 + 335.2 + 620.62,
            "trips": 29,
            "accidents": 0,
            "vehicle": "bobtail",
            "route": "short",
        },
    }

    target_kmpl = {
        ("tanker", "long"): 3.50,
        ("tanker", "short"): 3.25,
        ("bobtail", "long"): 3.60,
        ("bobtail", "short"): 3.35,
    }

    candidates = []
    coaching_list = []

    for name, d in drivers.items():
        kmpl = calculate_true_kmpl(d["run"], d["fuel"])
        if kmpl is None:
            coaching_list.append((name, 0.0, "Missing or zero fuel data"))
            continue

        baseline = target_kmpl.get((d["vehicle"], d["route"]), 3.40)
        kmpl_gap = kmpl - baseline

        if d["accidents"] > 0:
            coaching_list.append((name, kmpl, f"Accident record ({d['accidents']})"))
            continue

        if d["run"] < 3000 or d["trips"] < 15:
            coaching_list.append((name, kmpl, "Below minimum run/trip threshold"))
            continue

        score = (kmpl_gap * 100) + (d["run"] / 1000)
        candidates.append((score, kmpl, d["run"], name))

        if kmpl_gap < 0:
            coaching_list.append((name, kmpl, f"Below baseline by {abs(kmpl_gap):.2f} KMPL"))

    candidates.sort(reverse=True)

    print("=== Reward Winner ===")
    if candidates:
        score, kmpl, run, name = candidates[0]
        print(f"Winner: {name} | KMPL: {kmpl:.2f} | Run: {run} km | Score: {score:.2f}")
    else:
        print("No eligible winner found.")

    print("\n=== Needs Review / Coaching ===")
    for name, kmpl, reason in coaching_list:
        print(f"- {name}: {kmpl:.2f} KMPL -> {reason}")


if __name__ == "__main__":
    main()

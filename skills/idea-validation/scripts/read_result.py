#!/usr/bin/env python3
"""Reads the result of a small validation test without flattering it.

    read_result.py --shown 40 --paid 2 --needed 5
    read_result.py --shown 40 --paid 3 --needed 5 --friends-shown 10 --friends-paid 2
    read_result.py --plan --needed 5            how many people to show the offer to
    read_result.py --shown 300 --paid 21 --needed 5 --signal "email sign-ups"

--needed is the share of people who must buy for the plan to work, in percent. Take it
from the cookbook tool: `python3 scripts/cookbook_tool.py run honest-validation ...`
("Share of people who must buy").

What it adds to that tool: the range of true rates that fit the result (a 95% Wilson
interval), how likely a result this low would be if the plan were sound, how likely a
result this high would be from an idea half as good, and the result with friends removed.

It does arithmetic only. It cannot tell whether the people in the test were typical,
and it treats every "yes" as equal: a deposit and an email address are not.

Standard library only. No network access. Nothing is written.
"""
import argparse
import math
import sys

MONEY = ("payments", "paid", "deposits", "signed orders", "pre-orders")


def wilson(successes, n, z=1.96):
    if n == 0:
        return 0.0, 1.0
    p = successes / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return max(0.0, centre - half), min(1.0, centre + half)


def at_most(k, n, p):
    """Probability of k or fewer successes in n tries at rate p."""
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, k + 1))


def at_least(k, n, p):
    return 1.0 if k <= 0 else 1 - at_most(k - 1, n, p)


def pct(x):
    if 0 < x < 0.001:
        return "under 0.1%"
    if 0.995 < x < 1:
        return "over 99%"
    return f"{x * 100:.1f}%" if x < 0.1 else f"{x * 100:.0f}%"


def plan(needed):
    print(f"# Planning a test for a needed rate of {pct(needed)}\n")
    print("| People who see the offer | Threshold (payments) | Chance a sound idea scores zero | Chance a sound idea misses the threshold |")
    print("|---|---|---|---|")
    for n in (10, 20, 30, 40, 60, 80, 100, 150, 200, 300, 500, 1000):
        threshold = max(1, math.ceil(n * needed))
        print(f"| {n} | {threshold} | {pct((1 - needed) ** n)} | {pct(at_most(threshold - 1, n, needed))} |")
    for limit in (0.30, 0.10):
        n = math.ceil(math.log(limit) / math.log(1 - needed))
        print(f"\nTo keep the chance of a false zero under {pct(limit)}, show the offer to at least {n} people.")
    print("\nThe last column is high for every test size, because the threshold sits at the needed "
          "rate itself. That is why a result just under the threshold calls for conversations with "
          "the people who said no, and only a result far below it, or a zero in a large test, calls "
          "for stopping.")


def read(args, needed):
    shown, paid = args.shown, args.paid
    if paid > shown:
        sys.exit("More payments than people shown the offer. Check the numbers.")
    threshold = max(1, math.ceil(shown * needed))
    money = args.signal.lower() in MONEY
    low, high = wilson(paid, shown)
    print(f"# Result: {paid} of {shown} ({args.signal})\n")
    print(f"- Observed rate: {pct(paid / shown)}. Needed: {pct(needed)}. Threshold for this test size: {threshold}.")
    print(f"- Rates that fit this result (95% interval): {pct(low)} to {pct(high)}.")
    if paid < threshold:
        print(f"- If the true rate were exactly the needed {pct(needed)}, a result of {paid} or fewer "
              f"would happen {pct(at_most(paid, shown, needed))} of the time.")
    else:
        print(f"- If the true rate were only half the needed rate, a result of {paid} or more "
              f"would still happen {pct(at_least(paid, shown, needed / 2))} of the time.")
    print()
    if low >= needed:
        verdict = "Above the needed rate even at the low end of the interval. Go on."
        if money:
            verdict += " Treat every payment as a commitment: deliver or refund."
    elif paid >= threshold:
        verdict = ("At or above the threshold, but the interval still includes rates below what the plan needs. "
                   "Go on to the next, larger step. Do not treat this as proof.")
    elif high < needed:
        verdict = ("Below the needed rate even at the high end of the interval. The test says no to this offer "
                   "for this group at this price. Talk to those who said no, then change one thing or stop.")
    elif paid == 0:
        verdict = (f"Zero, in a test where a sound idea scores zero {pct((1 - needed) ** shown)} of the time. "
                   "Too small to say stop. Show the offer to more people before changing anything.")
    else:
        verdict = ("Below the threshold, and the test is too small to rule the plan out. Do not move the "
                   "threshold. Talk to those who said no, then run a larger test or change one thing.")
    print(f"**Reading:** {verdict}")
    if args.friends_shown:
        fs, fp = args.friends_shown, args.friends_paid
        if fs > shown or fp > paid or fp > fs:
            sys.exit("Friends are counted inside --shown and --paid. Their numbers cannot be larger.")
        rest_shown, rest_paid = shown - fs, paid - fp
        print(f"\n## Without friends and family: {rest_paid} of {rest_shown}\n")
        if rest_shown == 0:
            print("Everyone in the test was a friend. This result says nothing about strangers. "
                  "Run the test again with people you do not know.")
        else:
            rlow, rhigh = wilson(rest_paid, rest_shown)
            rthreshold = max(1, math.ceil(rest_shown * needed))
            print(f"- Observed rate: {pct(rest_paid / rest_shown)}. Threshold for {rest_shown} people: {rthreshold}.")
            print(f"- Rates that fit: {pct(rlow)} to {pct(rhigh)}.")
            if paid >= threshold and rest_paid < rthreshold:
                print("- **The threshold was reached only thanks to friends.** Use the result without them.")
    if not money:
        print(f"\nNote: '{args.signal}' is weaker than money. People say yes more easily than they pay. "
              "Decide before the test how many of these you expect to turn into payments, and test that next.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--needed", type=float, required=True,
                        help="share of people who must buy for the plan to work, in percent (e.g. 5)")
    parser.add_argument("--shown", type=int, help="how many people saw the offer")
    parser.add_argument("--paid", type=int, help="how many paid, signed or otherwise committed")
    parser.add_argument("--friends-shown", type=int, default=0, help="of those shown, how many were friends or family")
    parser.add_argument("--friends-paid", type=int, default=0, help="of those who paid, how many were friends or family")
    parser.add_argument("--signal", default="payments", help="what was counted (default: payments)")
    parser.add_argument("--plan", action="store_true", help="show test sizes for this needed rate instead of reading a result")
    args = parser.parse_args()
    if not 0 < args.needed < 100:
        parser.error("--needed is a percentage between 0 and 100")
    needed = args.needed / 100
    if args.plan:
        plan(needed)
        return
    if args.shown is None or args.paid is None:
        parser.error("give --shown and --paid, or --plan")
    if args.shown <= 0 or args.paid < 0:
        parser.error("--shown must be above zero and --paid cannot be negative")
    read(args, needed)


if __name__ == "__main__":
    main()

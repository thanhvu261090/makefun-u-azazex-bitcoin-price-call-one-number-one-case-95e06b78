import os

# Bitcoin price call for 21:00 WIB (14:00 UTC) on 5 December 2026.
# Call: $52,900 — a mean-reversion bounce toward the $52,884 realized
# price after the -12% flush to $50,855 on record ETF outflows.
ENTRY = (
    "BTC/USD: $52,900 at 21:00 WIB (14:00 UTC), 5 Dec 2026. "
    "After the -12% flush to $50,855 on record ETF outflows and "
    "$2.64B liquidations, sellers are exhausted and price reverts "
    "toward the $52,884 realized price. "
    "Wrong if $50,855 breaks \u2014 then $49,500."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()

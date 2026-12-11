#!/usr/bin/env python3
"""Fetch the latest Lufot CC BY 4.0 open dataset from https://lufot.com/terapi/veriler/veri.json."""

import json
import sys
import urllib.request

URL = "https://lufot.com/terapi/veriler/veri.json"


def main() -> int:
    req = urllib.request.Request(URL, headers={"User-Agent": "lufot-open-data-client/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    print(f"Source: {data['source']['url']} ({data['source']['license']})")
    print(f"Generated: {data['generatedAt']}")
    overall = data["sessionFeesTry"]["overall"]
    print(
        f"Overall median: {overall['medianTry']} TRY "
        f"(n={overall['therapistCount']}, range={overall['lowestTry']}-{overall['highestTry']} TRY)"
    )
    print("\nTop cities:")
    for row in data["sessionFeesTry"].get("byCity", [])[:10]:
        print(
            f"  - {row['city']}: median {row['medianTry']} TRY "
            f"(n={row['therapistCount']}, {row['lowestTry']}-{row['highestTry']} TRY)"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())

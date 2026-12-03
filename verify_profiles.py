"""Check all 28 entries of each integer identity printed in the paper."""

# Left, middle, and right in the original problem. Each dictionary maps a
# starting column to the multiplicity of the profile and its reflected copy.
CERTIFICATES = {
    3: ({0: 15, 4: 7, 5: 1, 7: 3, 11: 6, 15: 1},
        {0: 3, 1: 3, 4: 4, 5: 4, 6: 1, 7: 3, 8: 4, 9: 4, 10: 2, 11: 3, 12: 2}, 33),
    2: ({0: 16, 3: 10, 4: 4, 6: 1, 8: 2, 10: 1, 15: 1, 17: 1},
        {0: 4, 4: 2, 5: 2, 6: 3, 7: 3, 8: 5, 9: 3, 10: 5, 11: 4, 12: 5}, 36),
    1: ({0: 14, 2: 3, 5: 1, 19: 2, 21: 8},
        {4: 1, 6: 4, 7: 3, 8: 4, 9: 4, 10: 4, 11: 4, 12: 4}, 28),
}


def verify_profiles():
    side = 28
    for arm, (row_weights, column_weights, expected) in CERTIFICATES.items():
        if sum(row_weights.values()) != sum(column_weights.values()):
            raise ValueError(f"Unequal numbers of profiles for P{arm}")
        row_profile = [1] * 5
        row_profile[0] += 1
        row_profile[arm] += 1
        totals = [0] * side
        for profile, weights in ((row_profile, row_weights), ([1, 5, 1], column_weights)):
            for offset, multiplicity in weights.items():
                if not (0 <= offset <= side - len(profile) and multiplicity > 0):
                    raise ValueError(f"Invalid coefficient for P{arm}")
                for i, height in enumerate(profile, start=offset):
                    totals[i] += multiplicity * height
                    totals[side - 1 - i] += multiplicity * height
        if totals != [expected] * side:
            raise ValueError(f"Unbalanced profile sum for P{arm}: {totals}")
        print(f"P{arm}: all {side} profile entries equal {expected}")


if __name__ == "__main__":
    verify_profiles()

def cash_out(amt: int) -> list[int]:
    denominations = [500, 100, 50, 25, 10, 5, 1]
    bills = []

    if amt < 0:
        raise ValueError(
            f"Invalid amount: {amt}.  Must "
            "be a positive integer or zero."
        )

    for denomination in denominations:
        while amt >= denomination:
            bills.append(denomination)
            amt -= denomination

    return bills


def comma_formatted_str_list(*names: str) -> str:
    if not names:
        return ""
    if len(names) == 1:
        return names[0]
    return ", ".join(names[:-1]) + " and " + names[-1]
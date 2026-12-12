"""Convert between Indonesian Rupiah (IDR) and Korean Won (KRW)."""

from decimal import Decimal, InvalidOperation


def convert_idr_to_krw(amount_idr: Decimal, rate_krw_per_idr: Decimal) -> Decimal:
    """Return the KRW value for an IDR amount at the given exchange rate."""
    return amount_idr * rate_krw_per_idr


def convert_krw_to_idr(amount_krw: Decimal, rate_krw_per_idr: Decimal) -> Decimal:
    """Return the IDR value for a KRW amount at the given exchange rate."""
    return amount_krw / rate_krw_per_idr


def main() -> None:
    print("IDR <-> KRW Exchange Calculator")
    print("1. IDR to KRW")
    print("2. KRW to IDR")

    try:
        direction = input("Choose conversion (1 or 2): ").strip()
        if direction not in ("1", "2"):
            print("Please choose 1 or 2.")
            return

        source_currency = "IDR" if direction == "1" else "KRW"
        amount = Decimal(input(f"Amount in {source_currency}: ").strip())
        rate = Decimal(input("Exchange rate (KRW per 1 IDR): ").strip())
    except InvalidOperation:
        print("Please enter valid numbers.")
        return

    if not amount.is_finite() or amount < 0:
        print(f"The {source_currency} amount must be a finite number greater than or equal to zero.")
        return
    if not rate.is_finite() or rate <= 0:
        print("The exchange rate must be a finite number greater than zero.")
        return

    if direction == "1":
        result = convert_idr_to_krw(amount, rate)
        print(f"{amount:,.2f} IDR = {result:,.2f} KRW")
    else:
        result = convert_krw_to_idr(amount, rate)
        print(f"{amount:,.2f} KRW = {result:,.2f} IDR")


if __name__ == "__main__":
    main()

"""Convert Indonesian Rupiah (IDR) to Korean Won (KRW)."""

from decimal import Decimal, InvalidOperation


def convert_idr_to_krw(amount_idr: Decimal, rate_krw_per_idr: Decimal) -> Decimal:
    """Return the KRW value for an IDR amount at the given exchange rate."""
    return amount_idr * rate_krw_per_idr


def main() -> None:
    print("IDR to KRW Exchange Calculator")

    try:
        amount_idr = Decimal(input("Amount in IDR: ").strip())
        rate = Decimal(input("Exchange rate (KRW per 1 IDR): ").strip())
    except InvalidOperation:
        print("Please enter valid numbers.")
        return

    if not amount_idr.is_finite() or amount_idr < 0:
        print("The IDR amount must be a finite number greater than or equal to zero.")
        return
    if not rate.is_finite() or rate <= 0:
        print("The exchange rate must be a finite number greater than zero.")
        return

    amount_krw = convert_idr_to_krw(amount_idr, rate)
    print(f"{amount_idr:,.2f} IDR = {amount_krw:,.2f} KRW")


if __name__ == "__main__":
    main()

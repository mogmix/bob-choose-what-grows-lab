from decimal import Decimal
from uuid import UUID

import pytest

from banking_lab.banking import Account, BankingService, TransferOrder, TransferResult

SENDER = "DE89370400440532013000"
RECIPIENT = "DE27100777770345678901"
MISSING = "DE00000000000000000000"


def test_balance_lookup_returns_sample_account():
    service = BankingService()
    assert service.lookup_balance(SENDER) == Account(
        SENDER, "Max Mustermann", Decimal("5000"), Decimal("2000")
    )
    assert service.lookup_balance(MISSING) is None


def test_transfer_updates_both_balances_and_returns_transaction_id():
    service = BankingService()
    order = TransferOrder(SENDER, RECIPIENT, Decimal("150.25"), "Rent share")

    result = service.transfer(order)

    assert result.success
    assert result.message == "Instant transfer successful."
    assert result.transaction_id is not None
    assert result.transaction_id.startswith("TX-")
    assert UUID(result.transaction_id.removeprefix("TX-")).version == 4
    assert result.new_balance_eur == Decimal("4849.75")
    assert service.lookup_balance(SENDER) == Account(
        SENDER, "Max Mustermann", Decimal("4849.75"), Decimal("2000")
    )
    assert service.lookup_balance(RECIPIENT) == Account(
        RECIPIENT, "Erika Musterfrau", Decimal("12650.25"), Decimal("5000")
    )


@pytest.mark.parametrize(
    ("sender", "recipient", "amount", "message"),
    [
        (SENDER, RECIPIENT, "0", "Transfer amount must be greater than 0,00 €."),
        (SENDER, RECIPIENT, "-1", "Transfer amount must be greater than 0,00 €."),
        (SENDER, RECIPIENT, "NaN", "Transfer amount must be greater than 0,00 €."),
        (MISSING, RECIPIENT, "150", "Sender account not found."),
        (SENDER, RECIPIENT, "99999", "Transfer amount exceeds the daily limit."),
        (SENDER, MISSING, "150", "Recipient account not found."),
        (SENDER, SENDER, "150", "Sender and recipient must be different."),
    ],
)
def test_rejected_transfer_leaves_accounts_unchanged(
    sender, recipient, amount, message
):
    service = BankingService()
    before = service.lookup_balance(SENDER), service.lookup_balance(RECIPIENT)

    assert service.transfer(
        TransferOrder(sender, recipient, Decimal(amount), "Rent share")
    ) == TransferResult(False, message)
    assert (service.lookup_balance(SENDER), service.lookup_balance(RECIPIENT)) == before


def test_setting_limit_does_not_override_available_funds():
    service = BankingService()
    assert not service.set_daily_limit(MISSING, Decimal("10000"))
    assert not service.set_daily_limit(SENDER, Decimal("0"))
    assert service.set_daily_limit(SENDER, Decimal("10000"))
    assert service.lookup_balance(SENDER) == Account(
        SENDER, "Max Mustermann", Decimal("5000"), Decimal("10000")
    )
    assert service.transfer(
        TransferOrder(SENDER, RECIPIENT, Decimal("5001"), "Rent share")
    ) == TransferResult(False, "Insufficient funds.")

from dataclasses import dataclass, replace
from decimal import Decimal
from uuid import uuid4


@dataclass(frozen=True)
class Account:
    iban: str
    holder_name: str
    balance_eur: Decimal
    daily_limit_eur: Decimal


@dataclass(frozen=True)
class TransferOrder:
    sender_iban: str
    recipient_iban: str
    amount_eur: Decimal
    purpose: str


@dataclass(frozen=True)
class TransferResult:
    success: bool
    message: str
    transaction_id: str | None = None
    new_balance_eur: Decimal | None = None


def sample_accounts() -> dict[str, Account]:
    accounts = (
        Account(
            "DE89370400440532013000", "Max Mustermann", Decimal("5000"), Decimal("2000")
        ),
        Account(
            "DE27100777770345678901",
            "Erika Musterfrau",
            Decimal("12500"),
            Decimal("5000"),
        ),
    )
    return {account.iban: account for account in accounts}


class BankingService:
    def __init__(self) -> None:
        self._accounts = sample_accounts()

    def lookup_balance(self, iban: str) -> Account | None:
        return self._accounts.get(iban)

    def set_daily_limit(self, iban: str, new_limit_eur: Decimal) -> bool:
        account = self.lookup_balance(iban)
        if account is None or not new_limit_eur.is_finite() or new_limit_eur <= 0:
            return False
        self._accounts[iban] = replace(account, daily_limit_eur=new_limit_eur)
        return True

    def transfer(self, order: TransferOrder) -> TransferResult:
        amount = order.amount_eur
        if not amount.is_finite() or amount <= 0:
            return TransferResult(False, "Transfer amount must be greater than 0,00 €.")

        sender = self.lookup_balance(order.sender_iban)
        if sender is None:
            return TransferResult(False, "Sender account not found.")
        if amount > sender.daily_limit_eur:
            return TransferResult(False, "Transfer amount exceeds the daily limit.")
        if amount > sender.balance_eur:
            return TransferResult(False, "Insufficient funds.")

        recipient = self.lookup_balance(order.recipient_iban)
        if recipient is None:
            return TransferResult(False, "Recipient account not found.")
        if sender.iban == recipient.iban:
            return TransferResult(False, "Sender and recipient must be different.")

        new_balance = sender.balance_eur - amount
        self._accounts[sender.iban] = replace(sender, balance_eur=new_balance)
        self._accounts[recipient.iban] = replace(
            recipient, balance_eur=recipient.balance_eur + amount
        )
        return TransferResult(
            True, "Instant transfer successful.", f"TX-{uuid4()}", new_balance
        )

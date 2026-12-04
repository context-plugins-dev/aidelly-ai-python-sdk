from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class AiCreditBalance(SdkBaseModel):
    enforced: bool
    """Whether credit enforcement is active for this workspace."""

    workspace_id: OptionalNullable[UUID] = UNSET
    """Workspace ID."""

    balance: int
    """Total spendable credits (trial + included + purchased)."""

    plan_credits: int
    """Monthly included credits from the plan (0 if trialing)."""

    plan_id: str
    """Current plan tier (free, launch, scale, agency)."""

    billing_cycle: str
    """Billing cycle (monthly, annual)."""

    status: OptionalNullable[str] = UNSET
    """Account status."""

    trial_ends_at: OptionalNullable[RFC3339DateTime] = UNSET
    """ISO 8601 timestamp when trial ends (null if not trialing)."""

    is_trialing: Optional[bool] = UNSET
    """True if the account is currently in trial."""

    is_expired_trial: Optional[bool] = UNSET
    """True if the trial has expired."""

    is_plan_active: Optional[bool] = UNSET
    """True if the plan is active and not past due."""

    payg_enabled: bool
    """True if pay-as-you-go (overage) is enabled."""

    payg_rate_usd_per_credit: float
    """USD cost per credit for overage charges."""

    overage_metered_this_month: Optional[int] = UNSET
    """PAYG credits metered (charged) this month."""

    stripe_customer_id: OptionalNullable[str] = UNSET
    """Stripe customer ID."""

    stripe_subscription_id: OptionalNullable[str] = UNSET
    """Stripe subscription ID (for PAYG, not base plan)."""

    trial_balance: OptionalNullable[int] = UNSET
    """Spendable trial grant credits."""

    included_balance: OptionalNullable[int] = UNSET
    """Spendable included (plan) credits for current month."""

    purchased_balance: OptionalNullable[int] = UNSET
    """Spendable purchased add-on credits."""

    purchased_total: OptionalNullable[int] = UNSET
    """Total purchased credits (including spent)."""

    trial_total: OptionalNullable[int] = UNSET
    """Total trial grant credits (including spent/expired)."""

    included_total: OptionalNullable[int] = UNSET
    """Total included credits for current month."""

    credit_pool_total: OptionalNullable[int] = UNSET
    """Total spendable pool at start of period."""

    next_reset_at: OptionalNullable[RFC3339DateTime] = UNSET
    """ISO 8601 timestamp for next monthly reset (null if no included credits)."""

    ledger_version: OptionalNullable[int] = UNSET
    """Internal ledger version for debugging."""


class AiCreditBalanceDict(TypedDict):
    enforced: bool
    workspace_id: NotRequired[UUID | None]
    balance: int
    plan_credits: int
    plan_id: str
    billing_cycle: str
    status: NotRequired[str | None]
    trial_ends_at: NotRequired[RFC3339DateTime | None]
    is_trialing: NotRequired[bool]
    is_expired_trial: NotRequired[bool]
    is_plan_active: NotRequired[bool]
    payg_enabled: bool
    payg_rate_usd_per_credit: float
    overage_metered_this_month: NotRequired[int]
    stripe_customer_id: NotRequired[str | None]
    stripe_subscription_id: NotRequired[str | None]
    trial_balance: NotRequired[int | None]
    included_balance: NotRequired[int | None]
    purchased_balance: NotRequired[int | None]
    purchased_total: NotRequired[int | None]
    trial_total: NotRequired[int | None]
    included_total: NotRequired[int | None]
    credit_pool_total: NotRequired[int | None]
    next_reset_at: NotRequired[RFC3339DateTime | None]
    ledger_version: NotRequired[int | None]

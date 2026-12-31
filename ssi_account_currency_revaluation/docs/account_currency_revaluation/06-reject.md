# Reject Currency Revaluation

> **Module:** `ssi_account_currency_revaluation`\
> **Model:** `account.currency_revaluation`\
> **Menu:** Financial Accounting > Periodic Processing > Currency Revaluations\
> **Actor:** approver in group _Currency Revaluation — Validator_\
> **State:** `confirm` → `reject`\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` for this model grants `reject_ok` for state
  `confirm` to the actor's group.
- **Config:** An active `approval.template` for this model matches this record and has
  at least one approver level.
- **Access:** User is registered as an approver on the pending approval level (group
  _Currency Revaluation — Validator_ in the standard template).

## Flow

1. Open the **Financial Accounting > Periodic Processing > Currency Revaluations** menu.
2. Open the record to reject.
3. Click the **Reject** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Rejected**.
- No accounting entry is created.
- The **Restart** button is available to return the record to **Draft**.

# Approve Currency Revaluation

> **Module:** `ssi_account_currency_revaluation`\
> **Model:** `account.currency_revaluation`\
> **Menu:** Financial Accounting > Periodic Processing > Currency Revaluations\
> **Actor:** approver in group _Currency Revaluation — Validator_\
> **State:** `confirm` → `done`\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` for this model grants `approve_ok` for state
  `confirm` to the actor's group.
- **Config:** An active `approval.template` for this model matches this record and has
  at least one approver level.
- **Config:** An active `sequence.template` exists for this model.
- **Access:** User is registered as an approver on the pending approval level (group
  _Currency Revaluation — Validator_ in the standard template).

## Flow

1. Open the **Financial Accounting > Periodic Processing > Currency Revaluations** menu.
2. Open the record to approve.
3. Click the **Approve** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- When all approval levels are fulfilled, status changes to **Done**.
- The **Accounting Entry** on the **Accounting** tab is created and posted.
- The record receives its document number.
- While approval levels are still pending, status remains **Waiting for Approval**.

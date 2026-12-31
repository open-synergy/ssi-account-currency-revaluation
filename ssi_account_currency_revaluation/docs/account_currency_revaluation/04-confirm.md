# Confirm Currency Revaluation

> **Module:** `ssi_account_currency_revaluation`\
> **Model:** `account.currency_revaluation`\
> **Menu:** Financial Accounting > Periodic Processing > Currency Revaluations\
> **Actor:** user in group _Currency Revaluation — User_\
> **State:** `draft` → `confirm`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Config:** An active `policy.template` for this model grants `confirm_ok` for state
  `draft` to the actor's group.
- **Config:** An active `approval.template` for this model matches this record and has
  at least one approver level.
- **Config:** An active `sequence.template` exists for this model.
- **Access:** User is in group _Currency Revaluation — User_.

## Flow

1. Open the **Financial Accounting > Periodic Processing > Currency Revaluations** menu.
2. Open the record to confirm.
3. Click the **Confirm** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Waiting for Approval**.
- Approval records are created from the approval template.

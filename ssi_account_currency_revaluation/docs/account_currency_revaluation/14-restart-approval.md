# Restart Approval Currency Revaluation

> **Module:** `ssi_account_currency_revaluation`\
> **Model:** `account.currency_revaluation`\
> **Menu:** Financial Accounting > Periodic Processing > Currency Revaluations\
> **Actor:** user in group _Currency Revaluation — Validator_\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` for this model grants `restart_approval_ok`
  for state `confirm` to the actor's group.
- **Config:** An active `approval.template` for this model matches this record and has
  at least one approver level.
- **Access:** User is in group _Currency Revaluation — Validator_.

## Flow

1. Open the **Financial Accounting > Periodic Processing > Currency Revaluations** menu.
2. Open the record stuck in approval.
3. Click the **Restart Approval Process** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- The approval records are recreated from the matching approval template.
- Status remains **Waiting for Approval**.

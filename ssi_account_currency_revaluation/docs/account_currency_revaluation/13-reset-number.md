# Reset Document Number — Currency Revaluation

> **Module:** `ssi_account_currency_revaluation`\
> **Model:** `account.currency_revaluation`\
> **Menu:** Financial Accounting > Periodic Processing > Currency Revaluations\
> **Actor:** user in group _Currency Revaluation — Validator_\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Config:** An active `policy.template` for this model grants `manual_number_ok` for
  state `draft` to the actor's group.
- **Config:** An active `sequence.template` exists for this model.
- **Access:** User is in group _Currency Revaluation — Validator_.

## Flow

1. Open the **Financial Accounting > Periodic Processing > Currency Revaluations** menu.
2. Open the record whose document number will be reset.
3. Click the **Reset Document Number** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- The document number returns to **/**.
- A new number is assigned when the record is done.

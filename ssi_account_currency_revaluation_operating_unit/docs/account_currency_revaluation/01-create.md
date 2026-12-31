# Create Currency Revaluation

> **Module:** `ssi_account_currency_revaluation_operating_unit`
>
> **Extends:** `ssi_account_currency_revaluation` — model
> `account.currency_revaluation`, action `01-create`

## Additional Pre-Condition

- **Config:** Group `operating_unit.group_multi_operating_unit` is active. The
  **Operating Unit** field described below is only visible when this group is enabled.

## Additional Fields

When this module is installed, the create form gains one optional field:

- **Operating Unit**: The operating unit that owns the revaluation. Filled from the
  current user's default operating unit. Change it if needed. The accounting entry
  created when the revaluation is approved carries this operating unit.

## Modified — Record Visibility

- A user in the revaluation **Operating Unit** data ownership group also sees the
  revaluations whose **Operating Unit** is one of the operating units assigned to them
  (record rule `account_currency_revaluation_rule_ou`). This is not a Flow step.

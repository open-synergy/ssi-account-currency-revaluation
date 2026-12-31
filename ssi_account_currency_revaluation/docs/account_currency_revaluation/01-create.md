# Create Currency Revaluation

> **Module:** `ssi_account_currency_revaluation`\
> **Model:** `account.currency_revaluation`\
> **Menu:** Financial Accounting > Periodic Processing > Currency Revaluations\
> **Actor:** user in group _Currency Revaluation — User_\
> **State:** `—` → `draft`

## Pre-Condition

- **Data:** An account with a foreign **Account Currency** exists.
- **Data:** An unrealized gain account and an unrealized loss account exist.
- **Data:** A journal of type **Miscellaneous** exists.
- **Access:** User is in group _Currency Revaluation — User_.

## Flow

1. Open the **Financial Accounting > Periodic Processing > Currency Revaluations** menu.
2. Click the **Create** button.
3. Fill in the header fields:
   - **Date** _(required)_: Select the revaluation date.
   - **Account to Revaluate** _(required)_: Select an account that has a foreign
     currency. **Account Currency** is filled automatically.
4. Open the **Accounting** tab.
5. Check or fill in the accounting fields:
   - **Journal** _(required)_: Defaults from the company settings.
   - **Unrealized Gain Account** _(required)_: Defaults from the company settings.
   - **Unrealized Loss Account** _(required)_: Defaults from the company settings.
   - **Analytic Account**: Optional.
6. Click **Save**.

## Post-Condition

- A new record is created with status **Draft**.

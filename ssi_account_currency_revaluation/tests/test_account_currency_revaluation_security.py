# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestAccountCurrencyRevaluationSecurity(YamlTransactionCase):
    """Cover data ownership record rules of currency revaluations."""

    def test_account_currency_revaluation_security(self):
        """Run the record visibility scenario."""
        self.run_yaml_scenario("test_data_account_currency_revaluation_security.yaml")

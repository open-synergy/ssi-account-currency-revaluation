# Copyright 2024 OpenSynergy Indonesia
# Copyright 2024 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestAccountCurrencyRevaluation(YamlTransactionCase):
    """Cover the approval workflow of a currency revaluation."""

    def test_account_currency_revaluation(self):
        """Run the done and cancel workflow scenarios."""
        self.run_yaml_scenario("test_data_account_currency_revaluation.yaml")

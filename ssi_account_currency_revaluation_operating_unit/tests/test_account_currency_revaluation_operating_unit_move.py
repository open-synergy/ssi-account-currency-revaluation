# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestAccountCurrencyRevaluationOperatingUnitMove(YamlTransactionCase):
    """Cover the operating unit of the revaluation accounting entry."""

    def test_account_currency_revaluation_operating_unit_move(self):
        """Run the accounting entry operating unit scenario."""
        self.run_yaml_scenario(
            "test_data_account_currency_revaluation_operating_unit_move.yaml"
        )

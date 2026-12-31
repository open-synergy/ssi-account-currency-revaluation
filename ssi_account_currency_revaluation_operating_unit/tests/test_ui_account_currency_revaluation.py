# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiAccountCurrencyRevaluation(HttpSavepointCase):
    """Tour test for the Operating Unit field of currency revaluations."""

    @classmethod
    def setUpClass(cls):
        """Give ``admin`` the multi operating unit group and one unit.

        The Operating Unit field is only rendered for members of
        ``operating_unit.group_multi_operating_unit``.
        """
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")
        partner = cls.env["res.partner"].create({"name": "Tour CRV OU Partner"})
        cls.operating_unit = cls.env["operating.unit"].create(
            {
                "name": "Tour CRV Operating Unit",
                "code": "TCRVOU",
                "partner_id": partner.id,
            }
        )
        cls.env.ref("operating_unit.group_multi_operating_unit").sudo().write(
            {"users": [(4, cls.admin.id)]}
        )
        cls.admin.sudo().write(
            {
                "assigned_operating_unit_ids": [(4, cls.operating_unit.id)],
                "default_operating_unit_id": cls.operating_unit.id,
            }
        )

    def test_create(self):
        """Run the create tour of the Operating Unit field.

        IK: docs/account_currency_revaluation/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_account_currency_revaluation_operating_unit_"
            "account_currency_revaluation_create",
            login="admin",
        )

# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class AccountCurrencyRevaluation(models.Model):
    _name = "account.currency_revaluation"
    _inherit = [
        "account.currency_revaluation",
        "mixin.single_operating_unit",
    ]

    def _prepare_account_move(self):
        """Add the operating unit of the revaluation to the entry values.

        The document alone decides the operating unit of the accounting
        entry; without this value the entry would default to the unit of
        the approving user. The move lines copy it from the entry.

        :return: dict of ``account.move`` values
        """
        self.ensure_one()
        res = super()._prepare_account_move()
        # No guard: an empty unit on the document means no unit on the entry.
        res["operating_unit_id"] = self.operating_unit_id.id
        return res

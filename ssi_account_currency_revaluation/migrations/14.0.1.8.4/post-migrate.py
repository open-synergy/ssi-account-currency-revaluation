# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    """Allow restarting rejected currency revaluations.

    The restart policy detail is ``noupdate`` data whose ``state_ids`` were
    searched before the ``reject`` selection value existed on installed
    databases.

    :param env: Odoo environment
    :param version: installed version of the module before the upgrade
    """
    detail = env.ref(
        "ssi_account_currency_revaluation.policy_template_restart",
        raise_if_not_found=False,
    )
    if not detail:
        return
    reject = env["ir.model.fields.selection"].search(
        [
            ("field_id.model", "=", "account.currency_revaluation"),
            ("field_id.name", "=", "state"),
            ("value", "=", "reject"),
        ]
    )
    detail.write({"state_ids": [(4, record.id) for record in reject]})

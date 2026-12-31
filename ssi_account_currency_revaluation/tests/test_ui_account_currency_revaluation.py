# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiAccountCurrencyRevaluation(HttpSavepointCase):
    """Tour tests for the currency revaluation work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the accounts, journal and documents used by the tours."""
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")
        cls.eur = cls.env.ref("base.EUR")
        cls.eur.active = True
        cls.gain = cls._create_account(
            "TRVG01", "Tour Gain Account", "account.data_account_type_other_income"
        )
        cls.loss = cls._create_account(
            "TRVL01", "Tour Loss Account", "account.data_account_type_expenses"
        )
        cls.journal = cls.env["account.journal"].create(
            {"name": "Tour Revaluation Journal", "code": "TRVJ", "type": "general"}
        )
        cls.env.company.write(
            {
                "unrealized_gain_account_id": cls.gain.id,
                "unrealized_loss_account_id": cls.loss.id,
                "unrealized_journal_id": cls.journal.id,
            }
        )
        cls._create_foreign_account("TRVA01", "Tour Create Account")
        cls._create_document("TRVA02", "Tour Confirm Account")
        approve = cls._create_document("TRVA03", "Tour Approve Account")
        cls._create_entry(approve.account_id)
        reject = cls._create_document("TRVA04", "Tour Reject Account")
        cls._create_document("TRVA05", "Tour Cancel Account")
        restart = cls._create_document("TRVA06", "Tour Restart Account")
        approve.with_user(cls.admin).action_confirm()
        reject.with_user(cls.admin).action_confirm()
        reason = cls.env["base.cancel_reason"].create(
            {"name": "Tour Reason", "code": "TRVR", "global_use": True}
        )
        restart.with_user(cls.admin).action_cancel(reason)
        cls.env["account.currency_revaluation"].invalidate_cache()

    @classmethod
    def _create_account(cls, code, name, user_type, currency=False):
        """Create an account used as fixture.

        :param code: account code
        :param name: account name
        :param user_type: XML ID of the account type
        :param currency: ID of the foreign currency, if any
        :return: the created ``account.account`` record
        """
        return cls.env["account.account"].create(
            {
                "code": code,
                "name": name,
                "user_type_id": cls.env.ref(user_type).id,
                "currency_id": currency,
            }
        )

    @classmethod
    def _create_foreign_account(cls, code, name):
        """Create a current asset account kept in the foreign currency.

        :param code: account code
        :param name: account name
        :return: the created ``account.account`` record
        """
        return cls._create_account(
            code, name, "account.data_account_type_current_assets", cls.eur.id
        )

    @classmethod
    def _create_document(cls, code, name):
        """Create a draft revaluation owned by the tour user.

        :param code: code of the account to revaluate
        :param name: name of the account to revaluate
        :return: the created revaluation
        """
        account = cls._create_foreign_account(code, name)
        return cls.env["account.currency_revaluation"].create(
            {
                "user_id": cls.admin.id,
                "date": "2026-01-15",
                "account_id": account.id,
                "currency_id": cls.eur.id,
                "gain_account_id": cls.gain.id,
                "loss_account_id": cls.loss.id,
                "journal_id": cls.journal.id,
            }
        )

    @classmethod
    def _create_entry(cls, account):
        """Post a foreign currency journal entry on the account.

        :param account: account that receives the debit line
        """
        move = cls.env["account.move"].create(
            {
                "journal_id": cls.journal.id,
                "date": "2026-01-10",
                "line_ids": [
                    (
                        0,
                        0,
                        {
                            "name": "Tour debit",
                            "account_id": account.id,
                            "currency_id": cls.eur.id,
                            "amount_currency": 900.0,
                            "debit": 1000.0,
                        },
                    ),
                    (
                        0,
                        0,
                        {
                            "name": "Tour credit",
                            "account_id": cls.loss.id,
                            "credit": 1000.0,
                        },
                    ),
                ],
            }
        )
        move.action_post()

    def test_create(self):
        """Run the create tour of the currency revaluation.

        IK: docs/account_currency_revaluation/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_account_currency_revaluation_account_currency_revaluation_create",
            login="admin",
        )

    def test_confirm(self):
        """Run the confirm tour of the currency revaluation.

        IK: docs/account_currency_revaluation/04-confirm.md
        """
        self.start_tour(
            "/web",
            "ssi_account_currency_revaluation_account_currency_revaluation_confirm",
            login="admin",
        )

    def test_approve(self):
        """Run the approve tour of the currency revaluation.

        IK: docs/account_currency_revaluation/05-approve.md
        """
        self.start_tour(
            "/web",
            "ssi_account_currency_revaluation_account_currency_revaluation_approve",
            login="admin",
        )

    def test_reject(self):
        """Run the reject tour of the currency revaluation.

        IK: docs/account_currency_revaluation/06-reject.md
        """
        self.start_tour(
            "/web",
            "ssi_account_currency_revaluation_account_currency_revaluation_reject",
            login="admin",
        )

    def test_cancel(self):
        """Run the cancel tour of the currency revaluation.

        IK: docs/account_currency_revaluation/10-cancel.md
        """
        self.start_tour(
            "/web",
            "ssi_account_currency_revaluation_account_currency_revaluation_cancel",
            login="admin",
        )

    def test_restart(self):
        """Run the restart tour of the currency revaluation.

        IK: docs/account_currency_revaluation/12-restart.md
        """
        self.start_tour(
            "/web",
            "ssi_account_currency_revaluation_account_currency_revaluation_restart",
            login="admin",
        )

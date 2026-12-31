# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).


from odoo import api, fields, models

from odoo.addons.ssi_decorator import ssi_decorator


class AccountCurrencyRevaluation(models.Model):
    """
    Unrealized currency revaluation of a foreign currency account.
    Compares the posted balance of the account with its value at the rate
    of the revaluation date. Once approved, the difference is booked as an
    accounting entry against the unrealized gain or loss account.
    """

    _name = "account.currency_revaluation"
    _inherit = [
        "mixin.transaction_confirm",
        "mixin.transaction_done",
        "mixin.transaction_cancel",
    ]
    _description = "Currency Revaluation"

    # Multiple Approval Attribute
    _approval_from_state = "draft"
    _approval_to_state = "done"
    _approval_state = "confirm"
    _after_approved_method = "action_done"

    # Attributes related to add element on view automatically
    _automatically_insert_view_element = True

    # Attributes related to add element on form view automatically
    _automatically_insert_multiple_approval_page = True
    _automatically_insert_done_policy_fields = True
    _automatically_insert_done_button = True

    _statusbar_visible_label = "draft,confirm,done"
    _policy_field_order = [
        "confirm_ok",
        "approve_ok",
        "reject_ok",
        "restart_approval_ok",
        "cancel_ok",
        "restart_ok",
        "done_ok",
        "manual_number_ok",
    ]
    _header_button_order = [
        "action_confirm",
        "action_approve_approval",
        "action_reject_approval",
        "%(ssi_transaction_cancel_mixin.base_select_cancel_reason_action)d",
        "action_restart",
    ]

    # Attributes related to add element on search view automatically
    _state_filter_order = [
        "dom_draft",
        "dom_confirm",
        "dom_reject",
        "dom_done",
        "dom_cancel",
    ]

    # Sequence attribute
    _create_sequence_state = "done"

    date = fields.Date(
        string="Date",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
    )
    currency_id = fields.Many2one(
        string="Account Currency",
        comodel_name="res.currency",
        required=True,
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
    )
    company_currency_id = fields.Many2one(
        string="Company Currency",
        comodel_name="res.currency",
        related="company_id.currency_id",
        store=True,
        readonly=True,
    )
    account_id = fields.Many2one(
        string="Account to Revaluate",
        comodel_name="account.account",
        required=True,
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
    )
    gain_account_id = fields.Many2one(
        string="Unrealized Gain Account",
        comodel_name="account.account",
        required=True,
        ondelete="restrict",
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
    )
    loss_account_id = fields.Many2one(
        string="Unrealized Loss Account",
        comodel_name="account.account",
        required=True,
        ondelete="restrict",
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
    )
    analytic_account_id = fields.Many2one(
        string="Analytic Account",
        comodel_name="account.analytic.account",
        ondelete="restrict",
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
    )
    journal_id = fields.Many2one(
        string="Journal",
        comodel_name="account.journal",
        domain=[
            ("type", "=", "general"),
        ],
        required=True,
        ondelete="restrict",
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
    )
    move_id = fields.Many2one(
        string="Accounting Entry",
        comodel_name="account.move",
        ondelete="restrict",
        readonly=True,
    )

    @api.depends(
        "date",
        "account_id",
        "currency_id",
        "company_id",
    )
    def _compute_amount(self):
        """Compute the balance, rate, and unrealized gain or loss.

        The balances are summed from the posted journal items of
        ``account_id`` dated up to ``date``. They are converted at the rate
        of that date, and ``amount_diff`` is the converted amount minus the
        booked company currency balance. All amounts are zero while the
        account, date, or currency is missing. ``rate_quotation`` is always
        ``indirect``.
        """
        MoveLine = self.env["account.move.line"]
        Currency = self.env["res.currency"]
        for record in self:
            amount_in_company_currency = (
                amount_in_account_currency
            ) = rate_at_revaluation = amount_revaluation = amount_diff = 0.0
            rate_quotation = "indirect"

            criteria = [
                ("account_id", "=", record.account_id.id),
                ("date", "<=", record.date),
                ("move_id.state", "=", "posted"),
            ]
            if (
                record.account_id
                and record.date
                and record.currency_id
                and record.company_currency_id
            ):
                compute_result = MoveLine.read_group(
                    criteria,
                    fields=["account_id", "balance", "amount_currency"],
                    groupby=["account_id"],
                )
                if len(compute_result) > 0:
                    compute_result = compute_result[0]
                    amount_in_company_currency = compute_result["balance"]
                    amount_in_account_currency = compute_result["amount_currency"]

                rate_at_revaluation = Currency._get_conversion_rate(
                    record.currency_id,
                    record.company_currency_id,
                    record.company_id,
                    record.date,
                )
                amount_revaluation = record.currency_id._convert(
                    amount_in_account_currency,
                    record.company_currency_id,
                    record.company_id,
                    record.date,
                )
                amount_diff = amount_revaluation - amount_in_company_currency

            record.amount_in_company_currency = amount_in_company_currency
            record.amount_in_account_currency = amount_in_account_currency
            record.rate_at_revaluation = rate_at_revaluation
            record.amount_revaluation = amount_revaluation
            record.rate_quotation = rate_quotation
            record.amount_diff = amount_diff

    amount_in_company_currency = fields.Monetary(
        string="Amount in Company Currency",
        compute="_compute_amount",
        currency_field="company_currency_id",
        store=True,
        compute_sudo=True,
    )
    amount_in_account_currency = fields.Monetary(
        string="Amount in Account Currency",
        compute="_compute_amount",
        currency_field="currency_id",
        store=True,
        compute_sudo=True,
    )
    rate_at_revaluation = fields.Float(
        string="Revaluation Rate",
        compute="_compute_amount",
        store=True,
        compute_sudo=True,
    )
    rate_quotation = fields.Selection(
        string="Rate Quotation",
        compute="_compute_amount",
        store=True,
        compute_sudo=True,
        selection=[
            ("direct", "Direct"),
            ("indirect", "Indirect"),
        ],
    )
    amount_revaluation = fields.Monetary(
        string="Amount Revaluation",
        compute="_compute_amount",
        store=True,
        compute_sudo=True,
        currency_field="company_currency_id",
    )
    amount_diff = fields.Monetary(
        string="Unrealized Gain/Loss",
        compute="_compute_amount",
        store=True,
        compute_sudo=True,
        currency_field="company_currency_id",
    )
    state = fields.Selection(
        string="State",
        selection=[
            ("draft", "Draft"),
            ("confirm", "Waiting for Approval"),
            ("reject", "Rejected"),
            ("done", "Done"),
            ("cancel", "Cancelled"),
        ],
        default="draft",
        required=True,
        readonly=True,
    )

    @ssi_decorator.insert_on_form_view()
    def _insert_form_element(self, view_arch):
        if self._automatically_insert_view_element:
            view_arch = self._reconfigure_statusbar_visible(view_arch)
        return view_arch

    @api.model
    def _get_policy_field(self):
        res = super()._get_policy_field()
        policy_field = [
            "confirm_ok",
            "approve_ok",
            "done_ok",
            "cancel_ok",
            "reject_ok",
            "restart_ok",
            "restart_approval_ok",
            "manual_number_ok",
        ]
        res += policy_field
        return res

    @api.onchange(
        "company_id",
    )
    def onchange_gain_account_id(self):
        self.gain_account_id = False
        if self.company_id:
            self.gain_account_id = self.company_id.unrealized_gain_account_id

    @api.onchange(
        "company_id",
    )
    def onchange_loss_account_id(self):
        self.loss_account_id = False
        if self.company_id:
            self.loss_account_id = self.company_id.unrealized_loss_account_id

    @api.onchange(
        "company_id",
    )
    def onchange_journal_id(self):
        self.journal_id = False
        if self.company_id:
            self.journal_id = self.company_id.unrealized_journal_id

    def action_reload_accounting_entry(self):
        """Relink the accounting entry lines of each revaluation."""
        for record in self:
            record._reload_accounting_entry()

    def _reload_accounting_entry(self):
        """Link the journal items covered by this revaluation.

        Items previously linked to this document are released first. The
        linking criteria match the ones used by ``_compute_amount``.
        """
        self.ensure_one()
        obj_line = self.env["account.move.line"]
        obj_line.search([("currency_revaluation_id", "=", self.id)]).write(
            {"currency_revaluation_id": False}
        )
        criteria = [
            ("account_id", "=", self.account_id.id),
            ("currency_revaluation_id", "=", False),
            ("date", "<=", self.date),
            ("move_id.state", "=", "posted"),
        ]
        lines = obj_line.search(criteria)
        if len(lines) > 0:
            lines.write(
                {
                    "currency_revaluation_id": self.id,
                }
            )

    @api.onchange(
        "account_id",
    )
    def onchange_currency_id(self):
        self.currency_id = False
        if self.account_id and self.account_id.currency_id:
            self.currency_id = self.account_id.currency_id

    def _prepare_account_move(self):
        """Build the ``account.move`` values of the revaluation entry.

        Extension point: override to add header values to the entry.

        :return: dict of ``account.move`` values with two move lines
        """
        self.ensure_one()
        lines = []
        lines.append((0, 0, self._prepare_debit_move_line()))
        lines.append((0, 0, self._prepare_credit_move_line()))
        return {
            "name": self.name,
            "journal_id": self.journal_id.id,
            "date": self.date,
            "line_ids": lines,
        }

    def _prepare_account_move_line(
        self,
        name,
        account,
        debit,
        credit,
        analytic_account=False,
        currency=False,
        amount_currency=0.0,
    ):
        """Build the values of one revaluation move line.

        Extension point: override to add values to both move lines.

        :param name: label of the line (the document number is written)
        :param account: ``account.account`` record of the line
        :param debit: debit amount in company currency
        :param credit: credit amount in company currency
        :param analytic_account: ``account.analytic.account`` record
        :param currency: ``res.currency`` record of the line
        :param amount_currency: amount in ``currency``
        :return: dict of ``account.move.line`` values
        """
        self.ensure_one()
        return {
            "name": self.name,
            "account_id": account.id,
            "debit": debit,
            "credit": credit,
            "analytic_account_id": analytic_account and analytic_account.id or False,
            "currency_id": currency and currency.id or False,
            "amount_currency": amount_currency,
        }

    def _prepare_debit_move_line(self):
        """Build the debit line of the revaluation entry.

        :return: dict of ``account.move.line`` values
        """
        self.ensure_one()
        return self._prepare_account_move_line(
            name="Revaluation",
            account=self._get_debit_account(),
            debit=abs(self.amount_diff),
            credit=0.0,
            analytic_account=self.analytic_account_id,
            currency=self.currency_id,
            amount_currency=0.0,
        )

    def _prepare_credit_move_line(self):
        """Build the credit line of the revaluation entry.

        :return: dict of ``account.move.line`` values
        """
        self.ensure_one()
        return self._prepare_account_move_line(
            name="Revaluation",
            account=self._get_credit_account(),
            credit=abs(self.amount_diff),
            debit=0.0,
            analytic_account=self.analytic_account_id,
            currency=self.currency_id,
            amount_currency=0.0,
        )

    def _get_debit_account(self):
        """Return the account to debit.

        When ``amount_diff > 0`` the revaluated account is debited (and the
        gain account credited). Otherwise the loss account is debited (and
        the revaluated account credited).

        :return: ``account.account`` record
        """
        self.ensure_one()
        if self.amount_diff > 0:
            return self.account_id
        else:
            return self.loss_account_id

    def _get_credit_account(self):
        """Return the account to credit.

        When ``amount_diff > 0`` the gain account is credited (and the
        revaluated account debited). Otherwise the revaluated account is
        credited (and the loss account debited).

        :return: ``account.account`` record
        """
        self.ensure_one()
        if self.amount_diff > 0:
            return self.gain_account_id
        else:
            return self.account_id

    def _create_accounting_entry(self):
        """Create and post the revaluation accounting entry.

        :return: the posted ``account.move`` record
        """
        self.ensure_one()
        Move = self.env["account.move"]
        move = Move.create(self._prepare_account_move())
        move.action_post()
        return move

    def _prepare_done_data(self):
        """Add the revaluation accounting entry to the done values.

        Side effect: creates and posts the ``account.move`` of this
        document.

        :return: dict of values written when the document is done
        """
        _super = super()
        result = _super._prepare_done_data()
        result.update(
            {
                "move_id": self._create_accounting_entry().id,
            }
        )
        return result

    def action_cancel(self, cancel_reason_id=False):
        """Cancel the revaluation and remove its accounting entry.

        The linked entry is unlinked from the document, cancelled when it
        is posted, and then deleted.

        :param cancel_reason_id: ``base.cancel_reason`` record ID
        """
        _super = super()
        _super.action_cancel(cancel_reason_id)
        for record in self:
            if record.move_id:
                move = record.move_id
                record.write(
                    {
                        "move_id": False,
                    }
                )
                if move.state == "posted":
                    move.button_cancel()
                move.with_context(force_delete=True).unlink()

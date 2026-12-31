// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
odoo.define(
    "ssi_account_currency_revaluation.account_currency_revaluation_tour",
    function (require) {
        "use strict";

        var tour = require("web_tour.tour");

        // IK: docs/account_currency_revaluation/01-create.md
        tour.register(
            "ssi_account_currency_revaluation_account_currency_revaluation_create",
            {
                test: true,
                url: "/web",
            },
            [
                tour.stepUtils.showAppsMenuItem(),
                {
                    content: "Open the Financial Accounting app",
                    trigger:
                        '.o_app[data-menu-xmlid="ssi_financial_accounting.menu_root_financial_accounting"]',
                },
                {
                    content: "Open the Periodic Processing menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_financial_accounting.menu_periodic_processing"]',
                },
                {
                    content: "Open the Currency Revaluations menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_account_currency_revaluation.account_currency_revaluation_menu"]',
                },
                {
                    content: "Currency Revaluations list is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(Currency Revaluations)",
                    extra_trigger: ".o_list_view",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Click the Create button",
                    trigger: ".o_list_button_add",
                    extra_trigger: ".o_list_view",
                },
                {
                    content: "Form is open in edit mode",
                    trigger: ".o_form_view.o_form_editable",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Fill Date",
                    trigger: ".o_field_widget[name='date'] input",
                    run: "text 01/15/2026",
                },
                {
                    content: "Fill Account to Revaluate",
                    trigger: ".o_field_many2one[name='account_id'] input",
                    run: "text Tour Create Account",
                },
                {
                    content: "Pick Account to Revaluate from the dropdown",
                    trigger:
                        ".ui-autocomplete .ui-menu-item a:contains(Tour Create Account)",
                    in_modal: false,
                },
                {
                    content: "Open the Accounting tab",
                    trigger: ".o_notebook .nav-link:contains(Accounting)",
                },
                {
                    content: "Accounting fields are displayed",
                    trigger:
                        ".tab-pane.active .o_field_many2one[name='journal_id'] input",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Click Save",
                    trigger: ".o_form_button_save",
                },
                {
                    content: "Record is saved",
                    trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Status is Draft",
                    trigger:
                        ".o_statusbar_status .o_arrow_button[data-value='draft'].btn-primary",
                    extra_trigger: "body:not(:has(.modal))",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        );

        // IK: docs/account_currency_revaluation/04-confirm.md
        tour.register(
            "ssi_account_currency_revaluation_account_currency_revaluation_confirm",
            {
                test: true,
                url: "/web",
            },
            [
                tour.stepUtils.showAppsMenuItem(),
                {
                    content: "Open the Financial Accounting app",
                    trigger:
                        '.o_app[data-menu-xmlid="ssi_financial_accounting.menu_root_financial_accounting"]',
                },
                {
                    content: "Open the Periodic Processing menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_financial_accounting.menu_periodic_processing"]',
                },
                {
                    content: "Open the Currency Revaluations menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_account_currency_revaluation.account_currency_revaluation_menu"]',
                },
                {
                    content: "Currency Revaluations list is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(Currency Revaluations)",
                    extra_trigger: ".o_list_view",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Open the record",
                    trigger:
                        ".o_data_row:contains(Tour Confirm Account) .o_data_cell:first",
                },
                {
                    content: "Record form is displayed",
                    trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Click the Confirm button",
                    trigger: ".o_statusbar_buttons button[name='action_confirm']",
                    extra_trigger: ".o_form_view",
                },
                {
                    content: "Click OK on the confirmation dialog",
                    trigger: ".modal-footer button.btn-primary",
                    in_modal: true,
                },
                {
                    content: "Status is Waiting for Approval",
                    trigger:
                        ".o_statusbar_status .o_arrow_button[data-value='confirm'].btn-primary",
                    extra_trigger: "body:not(:has(.modal))",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        );

        // IK: docs/account_currency_revaluation/05-approve.md
        tour.register(
            "ssi_account_currency_revaluation_account_currency_revaluation_approve",
            {
                test: true,
                url: "/web",
            },
            [
                tour.stepUtils.showAppsMenuItem(),
                {
                    content: "Open the Financial Accounting app",
                    trigger:
                        '.o_app[data-menu-xmlid="ssi_financial_accounting.menu_root_financial_accounting"]',
                },
                {
                    content: "Open the Periodic Processing menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_financial_accounting.menu_periodic_processing"]',
                },
                {
                    content: "Open the Currency Revaluations menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_account_currency_revaluation.account_currency_revaluation_menu"]',
                },
                {
                    content: "Currency Revaluations list is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(Currency Revaluations)",
                    extra_trigger: ".o_list_view",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Open the record",
                    trigger:
                        ".o_data_row:contains(Tour Approve Account) .o_data_cell:first",
                },
                {
                    content: "Record form is displayed",
                    trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Click the Approve button",
                    trigger:
                        ".o_statusbar_buttons button[name='action_approve_approval']",
                    extra_trigger: ".o_form_view",
                },
                {
                    content: "Click OK on the confirmation dialog",
                    trigger: ".modal-footer button.btn-primary",
                    in_modal: true,
                },
                {
                    content: "Status is Done",
                    trigger:
                        ".o_statusbar_status .o_arrow_button[data-value='done'].btn-primary",
                    extra_trigger: "body:not(:has(.modal))",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        );

        // IK: docs/account_currency_revaluation/06-reject.md
        tour.register(
            "ssi_account_currency_revaluation_account_currency_revaluation_reject",
            {
                test: true,
                url: "/web",
            },
            [
                tour.stepUtils.showAppsMenuItem(),
                {
                    content: "Open the Financial Accounting app",
                    trigger:
                        '.o_app[data-menu-xmlid="ssi_financial_accounting.menu_root_financial_accounting"]',
                },
                {
                    content: "Open the Periodic Processing menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_financial_accounting.menu_periodic_processing"]',
                },
                {
                    content: "Open the Currency Revaluations menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_account_currency_revaluation.account_currency_revaluation_menu"]',
                },
                {
                    content: "Currency Revaluations list is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(Currency Revaluations)",
                    extra_trigger: ".o_list_view",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Open the record",
                    trigger:
                        ".o_data_row:contains(Tour Reject Account) .o_data_cell:first",
                },
                {
                    content: "Record form is displayed",
                    trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Click the Reject button",
                    trigger:
                        ".o_statusbar_buttons button[name='action_reject_approval']",
                    extra_trigger: ".o_form_view",
                },
                {
                    content: "Click OK on the confirmation dialog",
                    trigger: ".modal-footer button.btn-primary",
                    in_modal: true,
                },
                {
                    content: "Status is Rejected",
                    trigger:
                        ".o_statusbar_status .o_arrow_button[data-value='reject'].btn-primary",
                    extra_trigger: "body:not(:has(.modal))",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        );

        // IK: docs/account_currency_revaluation/10-cancel.md
        tour.register(
            "ssi_account_currency_revaluation_account_currency_revaluation_cancel",
            {
                test: true,
                url: "/web",
            },
            [
                tour.stepUtils.showAppsMenuItem(),
                {
                    content: "Open the Financial Accounting app",
                    trigger:
                        '.o_app[data-menu-xmlid="ssi_financial_accounting.menu_root_financial_accounting"]',
                },
                {
                    content: "Open the Periodic Processing menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_financial_accounting.menu_periodic_processing"]',
                },
                {
                    content: "Open the Currency Revaluations menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_account_currency_revaluation.account_currency_revaluation_menu"]',
                },
                {
                    content: "Currency Revaluations list is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(Currency Revaluations)",
                    extra_trigger: ".o_list_view",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Open the record",
                    trigger:
                        ".o_data_row:contains(Tour Cancel Account) .o_data_cell:first",
                },
                {
                    content: "Record form is displayed",
                    trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Click the Cancel button",
                    trigger: ".o_statusbar_buttons button:enabled:contains('Cancel')",
                    extra_trigger: ".o_form_view",
                },
                {
                    content: "Select the cancellation reason",
                    trigger:
                        ".o_field_widget[name='cancel_reason_id'] .o_radio_item:contains(Tour Reason) input",
                },
                {
                    content: "Click Confirm",
                    trigger: ".modal-footer button[name='action_confirm']",
                },
                {
                    content: "Click OK on the confirmation dialog",
                    trigger: ".modal-footer button.btn-primary",
                    in_modal: true,
                },
                {
                    content: "Status is Cancelled",
                    trigger:
                        ".o_statusbar_status .o_arrow_button[data-value='cancel'].btn-primary",
                    extra_trigger: "body:not(:has(.modal))",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        );

        // IK: docs/account_currency_revaluation/12-restart.md
        tour.register(
            "ssi_account_currency_revaluation_account_currency_revaluation_restart",
            {
                test: true,
                url: "/web",
            },
            [
                tour.stepUtils.showAppsMenuItem(),
                {
                    content: "Open the Financial Accounting app",
                    trigger:
                        '.o_app[data-menu-xmlid="ssi_financial_accounting.menu_root_financial_accounting"]',
                },
                {
                    content: "Open the Periodic Processing menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_financial_accounting.menu_periodic_processing"]',
                },
                {
                    content: "Open the Currency Revaluations menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_account_currency_revaluation.account_currency_revaluation_menu"]',
                },
                {
                    content: "Currency Revaluations list is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(Currency Revaluations)",
                    extra_trigger: ".o_list_view",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Open the record",
                    trigger:
                        ".o_data_row:contains(Tour Restart Account) .o_data_cell:first",
                },
                {
                    content: "Record form is displayed",
                    trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Click the Restart button",
                    trigger: ".o_statusbar_buttons button[name='action_restart']",
                    extra_trigger: ".o_form_view",
                },
                {
                    content: "Click OK on the confirmation dialog",
                    trigger: ".modal-footer button.btn-primary",
                    in_modal: true,
                },
                {
                    content: "Status is Draft",
                    trigger:
                        ".o_statusbar_status .o_arrow_button[data-value='draft'].btn-primary",
                    extra_trigger: "body:not(:has(.modal))",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        );
    }
);

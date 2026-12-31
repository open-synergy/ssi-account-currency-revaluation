// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
odoo.define(
    "ssi_account_currency_revaluation_operating_unit.account_currency_revaluation_tour",
    function (require) {
        "use strict";

        var tour = require("web_tour.tour");

        // IK: docs/account_currency_revaluation/01-create.md (E1 delta --
        // Additional Fields). Navigation comes from the base IK; the tour
        // only asserts the added field and stops there.
        tour.register(
            "ssi_account_currency_revaluation_operating_unit_account_currency_revaluation_create",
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
                    content: "Operating Unit field is visible on the form",
                    trigger:
                        ".o_form_view.o_form_editable .o_field_widget[name='operating_unit_id']",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        );
    }
);

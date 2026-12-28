# -*- coding: utf-8 -*-
from odoo.addons.account.tests.common import AccountTestInvoicingCommon
from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestInvoiceRtl(AccountTestInvoicingCommon):

    @classmethod
    def setUpClass(cls, chart_template_ref=None):
        super().setUpClass(chart_template_ref=chart_template_ref)
        cls.company = cls.company_data["company"]
        cls.company.write({
            "phone": "+218 91 000 0000",
            "email": "billing@example.com",
            "city": "Test City",
        })
        cls.product_a.default_code = "RTL-001"
        cls.invoice = cls.init_invoice(
            "out_invoice", partner=cls.partner_a, products=cls.product_a, amounts=[200.0],
        )
        cls.invoice.invoice_line_ids.discount = 10.0
        cls.invoice.action_post()

    def _render(self):
        html, _fmt = self.env["ir.actions.report"]._render_qweb_html(
            "account.account_invoices", self.invoice.ids)
        return html.decode()

    def test_rtl_layout_uses_company_data(self):
        html = self._render()
        self.assertIn('dir="rtl"', html)
        self.assertIn("inv-rtl", html)
        self.assertIn("/account_invoice_rtl_ar/static/src/fonts/Cairo-Regular.ttf", html)
        self.assertIn(self.company.name, html)
        self.assertIn("billing@example.com", html)
        self.assertIn("RTL-001", html)
        self.assertIn("بيانات العميل", html)
        # the 10% line discount shows the list price struck through under the net unit price
        self.assertIn("inv-was", html)

    def test_footer_note_from_system_parameter(self):
        self.assertNotIn("No returns accepted", self._render())
        self.env["ir.config_parameter"].sudo().set_param(
            "account_invoice_rtl_ar.footer_note", "No returns accepted")
        self.assertIn("No returns accepted", self._render())

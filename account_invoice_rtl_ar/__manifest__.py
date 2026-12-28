# -*- coding: utf-8 -*-
{
    "name": "Arabic RTL Invoice Layout",
    "summary": "Right-to-left Arabic layout (Cairo font) for the standard customer invoice PDF",
    "version": "17.0.1.0.0",
    "category": "Accounting/Accounting",
    "author": "Mohamed Ali Abohsan",
    "website": "https://github.com/DevMohamedAli/odoo17-account-invoice-rtl-ar",
    "license": "LGPL-3",
    "depends": [
        "account",
    ],
    "data": [
        "report/invoice_rtl.xml",
    ],
    "images": ["static/description/banner.png"],
    "installable": True,
    "application": False,
    "auto_install": False,
}

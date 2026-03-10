# Copyright 2026 Subteno (https://www.subteno.com)
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl).


from odoo import fields, models


class ResUsers(models.Model):
    _inherit = "res.users"
    is_customer = fields.Boolean(string="Is a Customer?")
    property_ids = fields.One2many(
        comodel_name="estate.property",
        inverse_name="res_user_id",
        string="Properties",
        domain=[("state", "not in", ["sold", "canceled"])],
    )

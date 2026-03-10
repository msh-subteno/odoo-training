# Copyright 2026 Subteno (https://www.subteno.com)
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl).

from odoo import api, fields, models


class EstatePropertyType(models.Model):
    _name = "estate.property.type"
    _description = "Estate Property Type"
    _order = "name"

    name = fields.Char(string="Name", required=True)
    property_ids = fields.One2many(comodel_name="estate.property", inverse_name="property_type_id", string="Properties")
    sequence = fields.Integer("Sequence", default=1, help="Used to order stages. Lower is better.")
    offer_ids = fields.One2many(
        related="property_ids.offer_ids", inverse_name="property_type_id", string="Offers", store=True
    )
    offer_count = fields.Integer(compute="_compute_offer_count", string=" Number of Offers", store=True)

    @api.depends("offer_ids")
    def _compute_offer_count(self):
        for record in self:
            record.offer_count = len(record.offer_ids)

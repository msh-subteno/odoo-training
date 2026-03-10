# Copyright 2026 Subteno (https://www.subteno.com)
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl).

from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import UserError


class EstatePropertyOffer(models.Model):
    _name = "estate.property.offer"
    _description = "Estate Property Offer"
    _order = "price desc"

    price = fields.Float(string="Price", required=True)
    partner_id = fields.Many2one(comodel_name="res.partner", string="Partner", required=True)
    property_id = fields.Many2one(comodel_name="estate.property", string="Property", required=True)
    property_type_id = fields.Many2one(related="property_id.property_type_id", string="Property Type", store=True)
    state = fields.Selection(
        [("draft", "Draft"), ("accepted", "Accepted"), ("refused", "Refused")], default="draft", string="State"
    )
    validity = fields.Integer(string="Validity (days)", default=7)
    date_deadline = fields.Date(string="Deadline", compute="_compute_date_deadline")

    @api.depends("validity")
    def _compute_date_deadline(self):
        create_date = fields.Date.context_today(self)
        for record in self:
            record.date_deadline = create_date + timedelta(days=record.validity)

    @api.model_create_multi
    def create(self, vals_list):
        offers = super().create(vals_list)
        for offer in offers:
            property_rec = offer.property_id

            if property_rec.best_price and offer.price <= property_rec.best_price:
                raise UserError("The offer price must be higher than the current best price.")

            property_rec.state = "offer_received"

        return offers

    def action_validate(self):
        for record in self:
            record.state = "accepted"
            record.property_id.state = "offer_accepted"
            record.property_id.selling_price = record.price

    def action_refuse(self):
        for record in self:
            record.state = "refused"

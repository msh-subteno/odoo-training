# Copyright 2026 Subteno (https://www.subteno.com)
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl).

from datetime import datetime

# from customer.tuto_profile.models import res_user
from dateutil.relativedelta import relativedelta

from odoo import api, fields, models
from odoo.exceptions import ValidationError
from odoo.tools import float_compare


class EstateProperty(models.Model):
    _name = "estate.property"
    _description = "Estate Property"
    _order = "id desc"

    name = fields.Char(string="Title", required=True)
    description = fields.Char(compute="_compute_description", store=True)
    postcode = fields.Char()
    date_availability = fields.Datetime(default=datetime.today() + relativedelta(months=3), copy=False)
    expected_price = fields.Float(required=True)
    selling_price = fields.Float(readonly=True, copy=False)
    price_pprice = fields.Float()
    best_price = fields.Float(compute="_compute_best_price", store=True)
    bedrooms = fields.Integer(default=2)
    living_area = fields.Integer()
    garden_area = fields.Integer()
    total = fields.Float(compute="_compute_total", inverse="_inverse_total", readonly=0)
    facades = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_orientation = fields.Selection([
        ("north", "North"),
        ("south", "South"),
        ("east", "East"),
        ("west", "West"),
    ])
    active = fields.Boolean(default=True)
    state = fields.Selection(
        [
            ("new", "New"),
            ("offer_received", "Offer Received"),
            ("offer_accepted", "Offer Accepted"),
            ("sold", "Sold"),
            ("canceled", "Canceled"),
        ],
        default="new",
        copy=False,
        required=True,
    )
    property_type_id = fields.Many2one(comodel_name="estate.property.type", string="Property Type")
    res_user_id = fields.Many2one(comodel_name="res.users", string="Salesman", default=lambda self: self.env.user)
    res_partner_id = fields.Many2one(comodel_name="res.partner", string="Buyer")
    tag_ids = fields.Many2many(comodel_name="estate.property.tag", string="Tags")
    offer_ids = fields.One2many(comodel_name="estate.property.offer", inverse_name="property_id", string="Offers")

    @api.depends("living_area", "garden_area")
    def _compute_total(self):
        for record in self:
            record.total = record.living_area + record.garden_area

    def _inverse_total(self):
        for record in self:
            if record.living_area and not record.garden_area:
                record.garden_area = record.total - record.living_area
            elif not record.living_area and record.garden_area:
                record.living_area = record.total - record.garden_area

    @api.depends("res_partner_id.name")
    def _compute_description(self):
        for record in self:
            record.description = f"Test for partner {record.res_partner_id.name}"

    @api.depends("offer_ids.price")
    def _compute_best_price(self):
        for recrod in self:
            best_price = 0.0
            for offer in recrod.offer_ids:
                if offer.price > best_price:
                    best_price = offer.price
            recrod.best_price = best_price

    @api.onchange("res_partner_id")
    def _onchange_buyer(self):
        if self.res_partner_id and self.res_partner_id == self.env.user.partner_id:
            return {
                "warning": {
                    "title": "Warning",
                    "message": "The buyer must be different from the salesman.",
                }
            }

    @api.onchange("garden")
    def _onchange_garden(self):
        for record in self:
            if record.garden:
                record.garden_orientation = "north"
                record.garden_area = 10

            else:
                record.garden_orientation = False
                record.garden_area = 0

    def action_sold(self):
        for record in self:
            record.state = "sold"

    def action_cancel(self):
        for record in self:
            record.state = "canceled"

    def action_set_new(self):
        for record in self:
            record.state = "new"

    def action_offer_received(self):
        for record in self:
            record.state = "offer_received"

    def action_offer_accepted(self):
        for record in self:
            record.state = "offer_accepted"

    @api.ondelete(at_uninstall=False)
    def _check_can_delete(self):
        for record in self:
            if record.state not in ("new", "canceled"):
                raise UserError(f"Cannot delete property '{record.name}' because its state is '{record.state}'.")

    @api.constrains("selling_price", "expected_price")
    def _check_price(self):
        for record in self:
            if float_compare(record.selling_price, 0.9 * record.expected_price, precision_digits=2) < 0:
                raise ValidationError("The selling price must be more than 90 percent of the expected price.")

    @api.constrains("expected_price", "selling_price")
    def _check_active(self):
        for record in self:
            if record.selling_price < 0 or record.expected_price < 0:
                raise ValidationError("The price must be positive.")

    sql_constraints = (
        ["check_price_positive", "CHECK(expected_price >= 0)", "The expected price must be positive."],
        ["check_selling_price_positive", "CHECK(selling_price >= 0)", "The selling price must be positive."],
        ["name_unique", "UNIQUE(name)", "The property title must be unique."],
    )

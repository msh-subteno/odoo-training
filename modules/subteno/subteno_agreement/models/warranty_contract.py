# Copyright 2025 Subteno (<https://www.subteno.com>)
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl).

import requests

from odoo import api, models


class SubtenoPublisherWarrantyContract(models.Model):
    _name = "subteno.publisher_warranty.contract"
    _description = "Subteno Publisher Warranty Contract"

    @api.model
    def get_overdue_date(self):
        """
        Get the overdue date from the publisher warranty server
        """
        return self.env["ir.config_parameter"].sudo().get_param("subteno_agreement.overdue_date")

    @api.model
    def _get_sys_logs(self):
        """
        Utility method to send a publisher warranty get logs messages.
        """
        arguments = {"arg0": str(self.env["publisher_warranty.contract"]._get_message())}
        url = self.env["ir.config_parameter"].sudo().get_param("subteno_agreement.url")
        response = requests.post(url, data=arguments, timeout=30)
        res = response.json()
        self.env["ir.config_parameter"].sudo().set_param("subteno_agreement.overdue_date", res.get("overdue_date", ""))
        return True

    def update_notification(self):
        """
        Send a message to Subteno's publisher warranty server
        """
        return self._get_sys_logs()

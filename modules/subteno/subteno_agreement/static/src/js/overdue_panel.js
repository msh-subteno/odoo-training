/** @odoo-module **/
import { useService } from "@web/core/utils/hooks";
import { _t } from "@web/core/l10n/translation";
import { Component, useState } from "@odoo/owl";

/**
 * Expiration panel
 *
 * Component representing the banner located on top of the home menu. Its purpose
 * is to display the expiration state of the current database and to help the
 * user to buy/renew its subscription.
 * @extends Component
 */
export class OverduePanel extends Component {
    static template = "OverduePanel";
    static props = {};

    setup() {
        this.overdue = useState(useService("subteno_agreement_overdue"));
    }

    get buttonText() {
        return _t("Retry");
    }

    get alertType() {
        const { daysLeft } = this.overdue;
        if (daysLeft <= 0) {
            return "danger";
        }
        return "warning";
    }

    get expirationMessage() {
        const { daysLeft } = this.overdue;
        if (daysLeft <= 0) {
            return _t("This Odoo has expired. ");
        }
        return _t("This Odoo will expire in %s. ", _t("%s days", daysLeft));
    }
}

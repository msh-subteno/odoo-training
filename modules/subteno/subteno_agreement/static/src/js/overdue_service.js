/** @odoo-module **/

import { registry } from "@web/core/registry";
import { session } from "@web/session";
import { deserializeDateTime, formatDate } from "@web/core/l10n/dates";
import { useService } from "@web/core/utils/hooks";
import { _t } from "@web/core/l10n/translation";
import { OverduePanel } from "./overdue_panel";

const { DateTime } = luxon;
import { Component, xml, useState } from "@odoo/owl";

function agreementDaysUntil(datetime) {
    if (datetime === undefined)
        return;
    const duration = datetime.plus({ days: 10 }).diff(DateTime.utc(), "days");
    if (duration.values)
        return Math.round(duration.values.days);
}

export class OverdueManager {
    constructor(env, { orm }) {
        this.env = env;
        this.orm = orm;
        this.overdueDate = session.overdue_date ? deserializeDateTime(session.overdue_date) : undefined;
    }

    get formattedExpirationDate() {
        return formatDate(this.overdueDate, { format: "DDD" });
    }

    get daysLeft() {
        if (this.overdueDate !== undefined)
            return agreementDaysUntil(this.overdueDate);
        return undefined;
    }

    async checkStatus() {
        await this.orm.call("subteno.publisher_warranty.contract", "update_notification", [[]]);

        const overdueDateStr = await this.orm.call("subteno.publisher_warranty.contract", "get_overdue_date");
        if (overdueDateStr)
            this.overdueDate = deserializeDateTime(overdueDateStr);
    }
}

class OverdueBlockUI extends Component {
    static props = {};
    // TODO the "o_blockUI" div in there seems useless (it has 0 height and thus displays and does nothing)
    static template = xml`
        <t t-if="overdue.daysLeft &lt;= 0">
            <div class="o_blockUI"/>
            <div style="position: absolute; top: 0; left: 0; right: 0; bottom: 0; z-index: 1100" class="d-flex align-items-center justify-content-center">
                <OverduePanel/>
            </div>
        </t>`;
    static components = { OverduePanel };
    setup() {
        this.overdue = useState(useService("subteno_agreement_overdue"));
    }
}

export const overdueService = {
    name: "subteno_agreement_overdue",
    dependencies: ["orm"],
    start(env, { orm }) {
        registry
            .category("main_components")
            .add("overdue_block_ui", { Component: OverdueBlockUI });
        return new OverdueManager(env, { orm });
    },
};

registry.category("services").add("subteno_agreement_overdue", overdueService);

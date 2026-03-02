/** @odoo-module **/

import { HomeMenu } from "@web_enterprise/webclient/home_menu/home_menu";
import { OverduePanel } from "./overdue_panel";
import { patch } from "@web/core/utils/patch";
import { useState } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";

patch(HomeMenu, {
    components: {
        ...HomeMenu.components,
        OverduePanel,
    },
});

patch(HomeMenu.prototype, {
    setup() {
        super.setup();
        this.overdue = useState(useService("subteno_agreement_overdue"));
    },
});

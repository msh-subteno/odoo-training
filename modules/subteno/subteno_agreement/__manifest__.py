# -*- coding: utf-8 -*-
# Copyright 2025 Subteno (<https://www.subteno.com>)
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl).
{
    'name': "Subteno Agreement",

    'summary': """
        This module computes the number of lines of code and the number of active users
        """,

    'description': """
        This module computes the number of lines of code and the number of active users
    """,

    'author': "Subteno IT",
    'website': "https://www.subteno.com",

    'category': 'Technical',
    'version': '19.0.1.0.0',
    'depends': ['mail_enterprise', 'web_enterprise'],
    'data': [
        'security/ir.model.access.csv',
        'data/base.xml',
        'data/ir_config_parameter_data.xml',
        'data/ir_cron_data.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'subteno_agreement/static/src/**/*',
        ],
    },
    'auto_install': True,
    'license': 'LGPL-3',
}

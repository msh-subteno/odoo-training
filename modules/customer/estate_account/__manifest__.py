# Copyright 2026 Subteno (https://www.subteno.com).
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

{
    'name': 'Estate Account',
    'version': '19.0.1.0',
    'category': 'Custom',
    'description': """estate account for tuto""",
    'author': 'Subteno',
    'website': 'https://www.subteno.com/',

    'depends': [
        'base',
        'account',
        'tuto_profile',
        'subteno_agreement',
    ],

    # Order alphabetically, if possible.
    'data': [
        # # Data
        # 'data/base.xml',

        # Reports

        # Security
        # 'security/ir.model.access.csv',
        # Templates

        # Wizards, before views because views can depend on wizards.

        # Views
       
        
        # Menus, after all the other elements as menu links can depend on them.
    ],

    'qweb': [
    ],

    'assets': {
        'web.assets_qweb': [
        ],

        'web.assets_frontend': [
        ],

        'web.assets_backend': [
        ],

        'web.report_assets_pdf': [
        ],

        'web.report_assets_common': [
        ],
    },

    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}

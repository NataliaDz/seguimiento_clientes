# -*- coding: utf-8 -*-
{
    'name': 'Seguimiento Clientes',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'Gestión de seguimiento de clientes',
    'description': 'Módulo para el seguimiento de clientes',
    'author': 'Tu Nombre',
    'depends': ['base', 'contacts'],
    'data': [
        'security/ir.model.access.csv',
        'views/cliente_views.xml',
    ],
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
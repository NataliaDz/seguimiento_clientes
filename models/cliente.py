# -*- coding: utf-8 -*-

from odoo import api, fields, models


class Cliente(models.Model):
    _name = 'seguimiento.clientes'
    _description = 'Seguimiento de Cliente'
    _order = 'create_date desc'

    name = fields.Char(string='Nombre', required=True)
    partner_id = fields.Many2one(
        'res.partner',
        string='Cliente',
        required=True,
        domain=[('customer_rank', '>', 0)]
    )
    estado = fields.Selection(
        [
            ('pendiente', 'Pendiente'),
            ('realizado', 'Realizado'),
        ],
        string='Estado',
        default='pendiente'
    )
    notas = fields.Text(string='Notas')
    fecha = fields.Date(string='Fecha', default=fields.Date.today)
    company_id = fields.Many2one(
        'res.company',
        string='Empresa',
        default=lambda self: self.env.company,
        required=True
    )

# _sql_constraints = [
    #     ('name_unique', 'unique(name)', 'Ya existe un seguimiento con este nombre.')
    # ]

    def action_realizado(self):
        self.write({'estado': 'realizado'})

    def action_pendiente(self):
        self.write({'estado': 'pendiente'})
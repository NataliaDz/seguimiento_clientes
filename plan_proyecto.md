# Plan de Implementación - Módulo Seguimiento Clientes (Odoo 19 CE)

**Práctica E1 UF1889**  
Versión: Odoo 19 Community Edition

---

## Bloque 1: Estructura y Manifiesto

### 1.1 Estructura de Carpetas

```
seguimiento_clientes/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   └── cliente.py
├── views/
│   ├── __init__.py
│   └── cliente_views.xml
└── security/
    ├── __init__.py
    └── ir.model.access.csv
```

### 1.2 Archivo `__manifest__.py`

```python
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
```

---

## Bloque 2: Modelo Python

### 2.1 Modelo Principal (`models/cliente.py`)

```python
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
    fecha = fields.Date(string='Fecha', default=fields.Date.today)
    estado = fields.Selection(
        [
            ('pendiente', 'Pendiente'),
            ('realizado', 'Realizado'),
        ],
        string='Estado',
        default='pendiente'
    )
    notas = fields.Text(string='Notas')
    company_id = fields.Many2one(
        'res.company',
        string='Empresa',
        default=lambda self: self.env.company,
        required=True
    )

    _sql_constraints = [
        ('name_unique', 'unique(name)', 'Ya existe un seguimiento con este nombre.')
    ]

    def action_realizado(self):
        self.write({'estado': 'realizado'})

    def action_pendiente(self):
        self.write({'estado': 'pendiente'})
```

### 2.2 Archivo `models/__init__.py`

```python
# -*- coding: utf-8 -*-

from . import cliente
```

---

## Bloque 3: Seguridad (CSV)

### 3.1 Archivo `security/ir.model.access.csv`

```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_seguimiento_clientes_cliente,seguimiento.clientes,model_seguimiento_clientes,,1,1,1,1
```

### 3.2 Archivo `security/__init__.py`

```python
# -*- coding: utf-8 -*-
```

---

## Bloque 4: Vistas XML

**Orden de carga**: primero vistas, luego acción, finalmente menús.

### 4.1 Archivo `views/cliente_views.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Vista List (Odoo 19) -->
    <record id="view_seguimiento_cliente_list" model="ir.ui.view">
        <field name="name">seguimiento.cliente.list</field>
        <field name="model">seguimiento.clientes</field>
        <field name="arch" type="xml">
            <list string="Clientes">
                <field name="name"/>
                <field name="partner_id"/>
                <field name="estado"/>
                <field name="fecha"/>
            </list>
        </field>
    </record>

    <!-- Vista Form -->
    <record id="view_seguimiento_cliente_form" model="ir.ui.view">
        <field name="name">seguimiento.cliente.form</field>
        <field name="model">seguimiento.clientes</field>
        <field name="arch" type="xml">
            <form string="Seguimiento de Cliente">
                <header>
                    <button name="action_realizado" string="Marcar Realizado" type="object" class="oe_highlight" invisible="estado != 'pendiente'"/>
                    <button name="action_pendiente" string="Marcar Pendiente" type="object" invisible="estado != 'realizado'"/>
                    <field name="estado" widget="statusbar" statusbar_visible="pendiente,realizado"/>
                </header>
                <sheet>
                    <group>
                        <group string="Información">
                            <field name="name"/>
                            <field name="partner_id"/>
                            <field name="fecha"/>
                        </group>
                    </group>
                    <group string="Notas">
                        <field name="notas"/>
                    </group>
                </sheet>
            </form>
        </field>
    </record>

    <!-- Vista Search -->
    <record id="view_seguimiento_cliente_search" model="ir.ui.view">
        <field name="name">seguimiento.cliente.search</field>
        <field name="model">seguimiento.clientes</field>
        <field name="arch" type="xml">
            <search string="Buscar Seguimientos">
                <field name="name"/>
                <field name="partner_id"/>
                <filter string="Pendiente" name="pendiente" domain="[('estado','=','pendiente')]"/>
                <filter string="Realizado" name="realizado" domain="[('estado','=','realizado')]"/>
            </search>
        </field>
    </record>

    <!-- Acción principal -->
    <record id="action_seguimiento_clientes" model="ir.actions.act_window">
        <field name="name">Seguimiento Clientes</field>
        <field name="res_model">seguimiento.clientes</field>
        <field name="view_mode">list,form</field>
    </record>

    <!-- Menú raíz -->
    <menuitem id="menu_seguimiento_clientes_root"
              name="Seguimiento Clientes"
              sequence="10"/>

    <!-- Submenú -->
    <menuitem id="menu_seguimiento_clientes"
              name="Clientes"
              parent="menu_seguimiento_clientes_root"
              action="action_seguimiento_clientes"
              sequence="1"/>
</odoo>
```

### 4.2 Archivo `views/__init__.py`

```python
# -*- coding: utf-8 -*-
```

---

## Bloque 5: Lógica de Botón

### 5.1 Métodos Python

```python
def action_realizado(self):
    self.write({'estado': 'realizado'})

def action_pendiente(self):
    self.write({'estado': 'pendiente'})
```

### 5.2 Botones en Vista Form

- `action_realizado`: cambia estado a "realizado" (visible si estado="pendiente")
- `action_pendiente`: cambia estado a "pendiente" (visible si estado="realizado")

---

## Bloque 6: Filtros de Búsqueda

### 6.1 Filtros en Vista Search

- **Filtros rápidos**: Pendiente, Realizado
- **Campos de búsqueda**: name, partner_id

---

## Bloque 7: Documentación de Evidencias

### 7.1 Checklist de Implementación

| # | Bloque | Descripción | Estado |
|-------|---------|-------------|--------|
| 1 | Estructura | Carpeta `seguimiento_clientes/` | ☐ |
| 2 | Manifiesto | `__manifest__.py` | ☐ |
| 3 | Init | `__init__.py` principal | ☐ |
| 4 | Init models | `models/__init__.py` | ☐ |
| 5 | Modelo | `models/cliente.py` | ☐ |
| 6 | CSV seguridad | `security/ir.model.access.csv` | ☐ |
| 7 | Init security | `security/__init__.py` | ☐ |
| 8 | Vistas XML | `views/cliente_views.xml` | ☐ |
| 9 | Init views | `views/__init__.py` | ☐ |

### 7.2 Comandos de Verificación

```bash
# Verificar sintaxis Python
python -m py_compile seguimiento_clientes/models/cliente.py

# Actualizar módulo en Odoo
odoo-bin -c odoo.conf -d odoo19_0104 -u seguimiento_clientes
```

### 7.3 Pruebas Manuales

1. **Instalación**: Instalar módulo en Odoo
2. **Crear registro**: Crear nuevo seguimiento
3. **Transición**: Cambiar estado de pendiente a realizado
4. **Filtros**: Verificar filtros de búsqueda

---

*Documento generado para Práctica E1 UF1889*
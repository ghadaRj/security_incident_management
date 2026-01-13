from odoo import models, fields


class CrmLead(models.Model):
    _inherit = 'crm.lead'

    security_incident_ids = fields.One2many(
        'security.incident',
        'lead_id',
        string="Security Incidents"
    )

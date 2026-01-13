from odoo import models, fields, api
import logging

_logger = logging.getLogger(__name__)

class SecurityIncident(models.Model):
    _name = 'security.incident'
    _description = 'Security Incident'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Title', required=True, tracking=True)
    description = fields.Text(string='Description')
    category = fields.Selection([
        ('phishing', 'Phishing'),
        ('malware', 'Malware'),
        ('ransomware', 'Ransomware'),
        ('other', 'Other')
    ], string='Category', default='other', tracking=True)
    state = fields.Selection([
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed')
    ], string='State', default='new', tracking=True)
    priority = fields.Selection([
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('critical', 'Critical')
    ], string='Priority', default='medium', tracking=True)
    date_reported = fields.Datetime(string='Reported On', default=fields.Datetime.now, tracking=True)
    responsible_id = fields.Many2one('res.users', string='Responsible', tracking=True)
    lead_id = fields.Many2one('crm.lead', string="Lead")



    @api.model
    def create(self, vals):
        rec = super().create(vals)
        _logger.info("✅ SecurityIncident created: %s (id=%s)", rec.name, rec.id)
        rec._notify_responsible()
        return rec

    def _notify_responsible(self):
        for rec in self:
            if not rec.responsible_id:
                continue

            partner_id = rec.responsible_id.partner_id.id
            rec.message_subscribe(partner_ids=[partner_id])
            rec.message_post(
                body=f"🚨 New incident '{rec.name}' has been assigned to {rec.responsible_id.name}.",
                message_type='notification',
                partner_ids=[partner_id],
                subtype_xmlid='mail.mt_comment'
            )
            rec.activity_schedule(
                activity_type_id=self.env.ref('mail.mail_activity_data_todo').id,
                user_id=rec.responsible_id.id,
                summary="New Security Incident Assigned",
                note=f"You have been assigned incident <b>{rec.name}</b>."
            )



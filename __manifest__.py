{
    'name': 'Security Incident Management',
    'version': '1.0',
    'summary': 'Manage cybersecurity incidents',
    'description': 'Module to track and manage cybersecurity incidents in the organization',
    'category': 'Tools',
    'author': 'Your Name',
    'depends': ['mail', 'crm'],
    'data': [
        'security/ir.model.access.csv',
        'views/security_incident_views.xml',
        'views/crm_lead_inherit.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}

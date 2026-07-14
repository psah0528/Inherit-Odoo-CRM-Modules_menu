{
    "name": "CRM Customer Attachment",
    "version": "18.0.1.0.0",
    "category": "CRM",
    "summary": "CRM Customer Attachment",
    "author": "Puja",
    "depends": [
        "crm",
        "mail",
    ],

    "data": [
    "security/ir.model.access.csv",

    "views/crm_lead_views.xml",

    "wizard/customer_preview_wizard.xml",
],

    "installable": True,
    "application": False,
}
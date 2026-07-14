from odoo import fields, models


class CrmLead(models.Model):
    _inherit = "crm.lead"

    customer_name = fields.Char(
        string="Customer Name"
    )

    customer_attachment_ids = fields.Many2many(
        comodel_name="ir.attachment",
        relation="crm_lead_attachment_rel",
        column1="lead_id",
        column2="attachment_id",
        string="Customer Details",
    )

    def action_preview_customer_details(self):
        self.ensure_one()

        if not self.customer_attachment_ids:
            return False

        wizard = self.env["customer.preview.wizard"].create({
            "attachment_id": self.customer_attachment_ids[0].id,
        })

        return {
            "name": "Customer Details Preview",
            "type": "ir.actions.act_window",
            "res_model": "customer.preview.wizard",
            "view_mode": "form",
            "res_id": wizard.id,
            "target": "new",
        }
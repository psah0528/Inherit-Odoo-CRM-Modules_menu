from odoo import api, fields, models


class CustomerPreviewWizard(models.TransientModel):
    _name = "customer.preview.wizard"
    _description = "Customer Preview Wizard"

    attachment_id = fields.Many2one(
        "ir.attachment",
        string="Attachment",
        readonly=True,
    )

    preview_html = fields.Html(
        string="Preview",
        compute="_compute_preview_html",
        sanitize=False,
    )

    @api.depends("attachment_id")
    def _compute_preview_html(self):
        for rec in self:
            rec.preview_html = ""

            if not rec.attachment_id:
                continue

            url = "/web/content/%s?download=false" % rec.attachment_id.id
            mimetype = rec.attachment_id.mimetype or ""

            # PDF Preview
            if mimetype == "application/pdf":
                rec.preview_html = """
                    <iframe src="%s"
                            width="100%%"
                            height="850px"
                            style="border:none;">
                    </iframe>
                """ % url

            # Image Preview
            elif mimetype.startswith("image/"):
                rec.preview_html = """
                    <div style="text-align:center;">
                        <img src="%s"
                             style="max-width:100%%;
                                    max-height:850px;
                                    border-radius:8px;"/>
                    </div>
                """ % url

            # Other Files
            else:
                rec.preview_html = """
                    <div style="text-align:center;
                                padding:40px;">
                        <h3>Preview is not available for this file.</h3>
                    </div>
                """
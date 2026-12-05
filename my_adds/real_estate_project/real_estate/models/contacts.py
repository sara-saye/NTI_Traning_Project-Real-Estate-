#from pydantic import ValidationError
#from odoo.exceptions import UserError
from odoo import models, fields

class Contact(models.Model):
    _inherit = 'res.users'

    def toggle_active(self):
        res = super(Contact, self).toggle_active()
        for rec in self:
            rec.write({'comment': 'active status changed'})
        return res  
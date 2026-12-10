from odoo import models, fields, api
from odoo.exceptions import UserError

class Tenant(models.Model):
    _name = 'real_estate.tenant'
    _description = 'Real Estate Tenant'
    _order = 'name asc'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    
    # === CORE FIELDS ===
    name = fields.Char(string='Tenant Name', required=True, index=True)
    email = fields.Char(string='Email', index=True)
    phone = fields.Char(string='Phone Number')
    mobile = fields.Char(string='Mobile Number')
    city = fields.Char(string='City')
    date_joined = fields.Date(string='Date Joined', default=fields.Date.today, readonly=True)
    date_of_birth = fields.Date(string='Date of Birth',tracking=True, required=True)
    notes = fields.Text(string='Notes')
    active = fields.Boolean(string='Active', default=True)
    property_type = fields.Selection([
        ('apartment', 'Apartment'),
        ('house', 'House'),
        ('villa', 'Villa'),
        ('commercial', 'Commercial'),
    ], string='Property Type', required=True)

    tenant_age = fields.Integer(string='Tenant Age',readonly=True)


    def show_name(self):

        if not self.env.user.has_group('real_estate.group_tenant_manager'):
            raise UserError("Only Tenant Managers can get tenant information.")
        for record in self:
            if record.active:
                record.write({'notes': 'Tenant is active.'})
            else:
                record.write({'notes': record.name})


    def calculate_age(self):
        for record in self:
            today = fields.Date.today()
            age = today.year - record.date_of_birth.year - ((today.month, today.day) < (record.date_of_birth.month, record.date_of_birth.day))
            record.tenant_age = age


    @api.model
    def create(self, vals):
        """Override create to generate Tenant reference"""
        vals['tenant_age'] = self.calculate_age()
        if not vals.get('email'):
            raise UserError("Email must be provided")
        return super(Tenant, self).create(vals)

    def write(self, vals):
        """Override write to update tenant_age if date_of_birth is changed"""
        vals['tenant_age'] = self.calculate_age()
        return super(Tenant, self).write(vals)

    def copy(self, default=None):
        default = dict(default or {})
        default.update({
            'name': self.name + ' (Copy)',
        })
        if self.property_type == 'villa':
            raise UserError("Cannot duplicate a tenant with property type 'villa'.")
        else:
            default.update({
                'notes': 'Not villa',
            })
        return super().copy(default)
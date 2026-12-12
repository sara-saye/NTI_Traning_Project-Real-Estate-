from odoo import api, models, fields        
from odoo.exceptions import UserError


class Lease(models.Model):
    _name = 'real_estate.lease'
    _description = 'Property Lease Agreement'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Lease Reference', required=True)
    property_id = fields.Many2one(
        'real_estate.property',
        string='Property',
        required=True,
        ondelete='cascade',
        index=True,
        tracking=True
    )
    tenant_id = fields.Many2one(
        'real_estate.tenant',
        string='Tenant',
        required=True,
        ondelete='cascade',
        index=True,
        tracking=True
    )
    start_date = fields.Date(string='Start Date',readonly=True)
    end_date = fields.Date(string='End Date', required=True)
    monthly_rent = fields.Float(string='Monthly Rent', required=True)
    deposit_paid = fields.Float(string='Deposit Paid')
    description = fields.Text(string='Description')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('at_risk', 'At Risk'),
        ('expired', 'Expired'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', required=True)
    created_by = fields.Many2one('res.users', string='Created By')

    ## Lease State Buttons 
    def mark_as_atrisk(self):
        """Mark lease as at risk"""
        for record in self:
            record.write({'state': 'at_risk'})

    def mark_as_expired(self):
        """Mark lease as expired"""
        for record in self:
            record.write({'state': 'expired'})


    def mark_as_draft(self):
        """Mark lease as draft"""
        for record in self:
            record.write({'state': 'draft'})

    def mark_as_active(self):
        """Mark lease as active"""
        for record in self:
            record.write({'state': 'active'})

    def mark_as_cancelled(self):
        """Mark lease as cancelled"""
        for record in self:
            record.write({'state': 'cancelled'})


    ##
    def get_tenant_name(self):
        for record in self:
            record.write({'description': f'Tenant: {record.tenant_id.name}'})



    @api.model
    def create(self, vals):
        """Override create to generate lease reference"""
        # if vals.get('name', 'New') == 'New':
        vals['name'] = self.env['ir.sequence'].next_by_code('real_estate.lease')
        vals['start_date'] = fields.Date.today()
        # if vals['monthly_rent'] <= 0:
        #     raise UserError("Monthly Rent must be greater than 0")
        property = self.env['real_estate.property'].browse(vals.get('property_id'))
        tenant = self.env['real_estate.tenant'].browse(vals.get('tenant_id'))
        vals['monthly_rent'] = property.price


        if self.env.user.has_group('real_estate.group_tenant_manager'):
            vals['deposit_paid'] = 0.2 * vals['monthly_rent']
            #vals['description'] = "created by manager"
        elif self.env.user.has_group('real_estate.group_tenant'):
            vals['deposit_paid'] = 0.1 * vals['monthly_rent']
            #vals['description'] = "created by tenant"

        # vals['deposit_paid'] = 0.1 * vals['monthly_rent']
        # vals['description'] = tenant.name + " " + property.name 
        return super(Lease, self).create(vals)

    def copy(self, default=None):
        default = dict(default or {})
        default.update({
            'state': 'draft',
            'reservation_time': False,
        })
        return super().copy(default)

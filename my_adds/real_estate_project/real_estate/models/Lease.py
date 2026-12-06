from odoo import models, fields


class Lease(models.Model):
    _name = 'real_estate.lease'
    _description = 'Property Lease Agreement'

    name = fields.Char(string='Lease Reference', required=True)
    property_id = fields.Many2one(
        'real_estate.property',
        string='Property',
        required=True,
        ondelete='cascade',
        index=True,
    )
    tenant_id = fields.Many2one(
        'real_estate.tenant',
        string='Tenant',
        required=True,
        ondelete='cascade',
        index=True,
    )
    start_date = fields.Date(string='Start Date', required=True)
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


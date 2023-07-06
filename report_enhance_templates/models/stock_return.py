from odoo import api, fields, models, _


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    is_return = fields.Boolean(string="", )


class ReturnPicking(models.TransientModel):
    _inherit = 'stock.return.picking'


    def _create_returns(self):
        return_vals,pick_type_id = super(ReturnPicking, self)._create_returns()
        picking = self.env['stock.picking'].browse(return_vals)
        picking.write({
            'is_return': True,
        })
        return return_vals,pick_type_id


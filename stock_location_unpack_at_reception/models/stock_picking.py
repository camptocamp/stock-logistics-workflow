# Copyright 2026 Camptocamp SA
# @author Ricardo Almeida Soares <ricardo.almeidasoares@camptocamp.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl)

from odoo import models


class StockPicking(models.Model):
    _inherit = "stock.picking"

    def _check_move_lines_map_quant(self, move_lines, package):
        # OVERRIDE: do not move a package of a location to unpack at reception
        # as a whole. Its content is taken out of it, so that any quantity can
        # be received, while the package stays where it arrived. A package
        # added as a whole by the user ("Add package") has a package level
        # already and is still moved so.
        if package.location_id.unpack_at_reception and not any(
            level.package_id == package for level in self.package_level_ids
        ):
            return False
        return super()._check_move_lines_map_quant(move_lines, package)

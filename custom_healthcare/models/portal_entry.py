# -*- coding: utf-8 -*-
from odoo import models


class PortalEntry(models.Model):
    _inherit = 'portal.entry'

    def _filter_visible_portal_cards(self):
        """Show the healthcare /my tiles only to the users concerned
        (same conditions as the former portal_my_home template)."""
        visible = super()._filter_visible_portal_cards()
        user = self.env.user
        conditions = {
            'custom_healthcare.portal_entry_healthcare': lambda: bool(
                self.env['healthcare.patient'].sudo().search_count(
                    [('partner_id', '=', user.partner_id.id)], limit=1)
                or (user.has_group('base.group_user')
                    and self.env['healthcare.patient'].sudo().search_count([], limit=1))
            ),
            'custom_healthcare.portal_entry_healthcare_gp': lambda: user.has_group(
                'custom_healthcare.group_healthcare_gp'),
            'custom_healthcare.portal_entry_healthcare_coordinator': lambda: user.has_group(
                'custom_healthcare.group_healthcare_coordinator'),
        }
        for xmlid, is_visible in conditions.items():
            entry = self.env.ref(xmlid, raise_if_not_found=False)
            if entry and entry in self:
                if is_visible():
                    visible |= entry
                else:
                    visible -= entry
        return visible

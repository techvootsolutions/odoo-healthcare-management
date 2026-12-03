# Changelog

All notable changes to the `custom_healthcare` module are documented here.

## [20.0.1.0.0] - 2026-12-02

- Migrated to Odoo 20 (official `odoo-bin upgrade_code` scripts, then manual review against the Odoo 20 sources); no functional change.
- Security: `ir.model.access.csv` and the record rules (`healthcare_security.xml`, `healthcare_inpatient_security.xml`, `healthcare_portal_security.xml`) converted to `security/ir.access.csv` (Odoo 20 `ir.access`), same permissions.
- Portal home: the "My Healthcare", "GP Workspace" and "Care Coordinator" tiles are now `portal.entry` records (`data/portal_entry_data.xml`); the per-user visibility of the former `portal_my_home` template is kept in `portal.entry._filter_visible_portal_cards`.
- Portal counters: `_prepare_home_portal_values` replaced by `_prepare_portal_counter_values` (appointment and active care plan counters).
- CRM lead form: Healthcare tab appended to the notebook (the `lead` page it followed was removed from Odoo 20).
- Discharge Summary report: removed the `report_file` field (dropped in Odoo 20) and fixed `report_name` (pointed to the non-existent `custom_healthcare_inpatient` module, the report could not be printed).
- Patient self-registration: added the missing `healthcare.practice.is_default_registration` field (practice form, "Practice Details") and `_get_registration_practice()`, used by `/patient/register` and the portal demo data (the demo data failed to load and the registration form could not work without them).
- Dashboard (OWL 3): `useProps` instead of `static props`, `ORM` / `ActionPlugin` / `NotificationPlugin` plugins, signal ref for the chart canvas, `this.` in templates, `t-out` instead of `t-esc`.
- Icons: Font Awesome replaced by Material Symbols in views, portal templates and dashboard (KPI, insight, queue and trend icons, refresh spinner).
- Views: dynamic date domains and `t-call` parameters updated by the official upgrade scripts; `fields.Date.from_string` replaced by `fields.Date.to_date`.
- Removed the obsolete `<delete model="ir.actions.server" id="action_healthcare_dashboard"/>` (clean-up of the pre-19.0.3.1.0 server action; the XML ID is now the dashboard client action, it only logged a "missing XML ID" warning on install).
- Removed the unused leftover files `__manifest__.py.bak` and `security/ir.model.access.csv.portal_backup`.

## [19.0.3.1.0] - 2026-07-29

- Redesigned Healthcare Dashboards as an OWL client action with KPI cards, highlights, and month charts.
- Replaced basic transient form dashboard navigation with a customer-friendly teal operations board.

## [19.0.3.0.0] - 2026-07-29

- CDS alert model with acknowledge/resolve workflow.
- Daily cron for overdue care activities, care gaps, missed appointments, high-risk and abnormal lab escalations.
- Population health SQL report (pivot/graph/list) with age band and care-gap metrics.
- Demo data seeder wizard (configurable patient volume).
- Dashboard tile for open CDS alerts.

## [19.0.2.0.0] - 2026-07-29

- Lab requests with test lines, abnormal flags, pending GP review, and activity on abnormal complete.
- Medicine catalog and prescriptions with dosage/frequency/duration and active medication sync to patient.
- Allergy keyword warning on prescriptions (block activate + clinician override).
- Allied healthcare sessions (assessment, goals, recommendations, progress, next review).
- Consultation shortcuts: Order Labs / Prescribe; referral shortcut: Allied Session.
- Dashboard KPIs for open labs, abnormal pending, active Rx, allied sessions MTD.
- Demo extended for Maria Santos lab, Rx, and dietician session.

## [19.0.1.0.0] - 2026-07-29

- Initial v1 Healthcare Operations Platform for Odoo 19.
- Practice management with CRM opportunity link for network onboarding.
- Patient registry with clinical context, risk level, and care assignment.
- Appointments, EMR-lite consultations, and referral workflow.
- Care plans with activity lines and mail activity generation on activate.
- Care coordinator menus (caseload, overdue follow-ups, high-risk patients).
- Chronic disease registry with care-gap tracking.
- Ops/clinical KPI dashboard (executive, coordinator, programme tiles).
- Demo data for the Maria Santos end-to-end care journey.

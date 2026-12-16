# Shared integration references

The files at this directory's root retain the Visitor & Customer contributions from main.
The `renter_equipment/` directory contains the Renter & Equipment controller registrations,
owned Prisma models, and application/schema patches from PR #42.

These are reference fragments, not standalone application modules or complete schemas.
Keep each contributor's files separate so updates do not replace another contributor's work.

The root application/schema patches describe stage 0 to stage 1. The renter patches
describe stage 2 to stage 3 and require the matching stage 2 baseline. Do not concatenate
these patches or apply them together against a single baseline. Model fragments also
require integration of their cross-model relations into the complete schema.

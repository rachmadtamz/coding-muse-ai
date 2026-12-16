# Migration: <from> → <to>

## Why
Problem with the current state, measured. What "done" looks like.

## Expand
New path added beside the old. Compatibility layer, feature flag, dual-write.

## Migrate
Increments, each verified, each with a rollback step:
1. <increment> → verify: <check> → rollback: <how>

## Contract
Old path removed after traffic/data confirmed moved. Deprecation notice,
replacement guide, removal date, remaining-user measurement.

## Risks
Data loss, downtime, partial migration states — and the rehearsal done on a copy.

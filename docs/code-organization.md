# Code organization

<one line: how this repo is laid out>

## The four roles (every file is exactly one)
- Entry point: the composition root -- wires, owns nothing
- Domain: core modules, one per bounded context -- the rules
- Adapters: fs / http / db / ui -- the only code at the edge
- Gates: tests, scripts, CI -- what keeps the others honest

## Directory map (one line per dir, naming its role)
  cli/ or app/       -- entry point (wire only)
  core/<contexts>    -- domain rules, by bounded context
  adapters/          -- fs, http, db, ui
  tests/ + scripts/  -- gates and checks

## Conventions
- module naming: suffixes and what each signals
- where new code goes: by bounded context, beside its rule
- forbidden: cross-context imports; domain logic in an
  adapter or the entry point

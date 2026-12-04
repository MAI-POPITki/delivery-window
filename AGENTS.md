# Lena northern-supply case

This branch adapts delivery-window for the Northern Supply case on the Lena.
The user explicitly requested a new branch in this repository; earlier instructions
about developing the separate testik project no longer govern this checkout.

- Work in `case/lena-northern-supply`; do not update main/lambda without a new user instruction.
- Reuse the existing M1/M2/loaders and the M3 service-first / HiGHS logic.
- Keep real measurements, archived backtests, synthetic operations and operator inputs distinct.
- Never infer channel depth, draft permission or road opening from gauge level / satellite water.
- New UI: `app/dashboard.py`; legacy UI: `app/legacy_dashboard.py`.
- Run the focused case tests, existing economic-planner and handling-weather checks after calculation changes.
- Keep model weights and immutable training archives intact; live inputs go to case runtime storage.
- Update reports/lena_case_implementation.md when behavior, evidence or limitations change.

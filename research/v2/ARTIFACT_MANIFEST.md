# v2 archive artifact manifest

The source snapshot reviewed for this addendum was supplied as a ZIP archive. The following files are the replay-critical artifacts from that archive:

- outputs/v2/RESEARCH.md — detailed mathematical derivation and scope.
- outputs/v2/verify_three.py — continuous three-point Bernstein verifier (requires NumPy and SymPy).
- outputs/v2/three_factors.json — exact rational SOS/outer-product factor data used by verify_three.py.
- outputs/v2/verify_four_host.py — finite-host exact dual-certificate verifier.
- outputs/v2/four_host_certificate.json — rational dual multipliers and PSD factor vectors used by verify_four_host.py.
- outputs/v2/verify_families.py — exact integer-exponent family checks.
- outputs/v2-localization/verify_shell.py — exact shell-certificate verifier.
- outputs/v2-localization/cap.json and outputs/v2-localization/unpaired.json — shell certificate data.
- outputs/certificate.py and outputs/two_point.py — original exact checks included in the snapshot.

The numerical exploration files under outputs/work/ are not proof certificates and are intentionally not promoted as theorem evidence.

**Publication note:** this commit adds the research summary and artifact inventory. The ZIP's verifier source and JSON certificate payloads are not yet copied into this GitHub repository. Do not describe the repository checkout as independently replayable for v2 until those files have been added and the commands have been run from the checkout.

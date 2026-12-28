# Clinical prediction candidate evidence

The focused controls are in tests/test_clinical_prediction.py. They cover
declared tasks, optional checks, synthetic order, negative scope and decision
boundaries, unresolved issues, package reopening, evidence references and
legacy isolation. Existing tests still exercise the original template,
default order, invalid fixtures and the unselected specialist placeholder.
These tests do not establish clinical correctness or natural-language behavior.

For an exact revision, run python -B -m unittest discover -s tests with
the pinned Framework variables from the repository workflow. Keep actual
test output, independent review, exact-main CI, tag, release and runtime
evidence separate from this commit-neutral source record.

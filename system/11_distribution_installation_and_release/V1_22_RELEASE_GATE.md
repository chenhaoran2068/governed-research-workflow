# Clinical prediction release gate

Release remains blocked until the reviewed commit, capability ledger, material
review, independent checks, protected main and its required matrix are verified
and the accountable human explicitly approves that exact commit, release notes,
tag v1.22.0 and GitHub Release. Candidate scope authorization is not C4.
Verify immutable releases again at the gate. After publication verify the
annotated tag, release, archive, installation receipt and runtime separately.
Stop on divergence. Never move a published tag or amend immutable history.

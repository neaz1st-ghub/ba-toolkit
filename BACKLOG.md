Sprint 3 Backlog (Pinned)

Let's officially add this to our roadmap:

S3-01 – Enhanced Column Structure Validation (No Mapping)

Objective:
Bring the same rich validation experience to comparisons without a mapping workbook.

Instead of:

Column structures do not match.

Show:

Column structures do not match.

Missing in NEW workbook:
• BALANCE
• RATE

Unexpected in NEW workbook:
• PRINCIPAL
• INTEREST_RATE

Design goal:

Reuse the same set-difference logic we've already developed.
Avoid duplicating validation code.
Provide consistent error messages whether mapping is used or not.
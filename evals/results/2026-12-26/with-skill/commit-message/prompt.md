Read skill/SKILL.md first and follow it for this request. The files are in the folder project/.

Tighten this commit message:

fix: comprehensively enhance date parsing robustness

This commit introduces a significant enhancement to the date parser, ensuring a seamless experience for all users. Dates such as 2024-02-30 were accepted and turned into 1 March. They are now rejected with an error. This change underscores our commitment to data quality.

BREAKING CHANGE: parse_date raises ValueError on dates that do not exist.

Fixes #212
Signed-off-by: Priya N <priya@example.org>

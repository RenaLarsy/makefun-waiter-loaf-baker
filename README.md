# Waiter Loaf Baker

Entry for the make.fun bounty "One Image: A Friendly Robot Trying to
Bake Bread" ($10 pool, blind rounds).

The picture: a tiny flour-dusted kitchen robot in an oversized chef
hat and bow tie proudly presents a hilariously lopsided sourdough
loaf on a silver serving tray, one end drooping over the tray's edge,
while it bows with its eyes squeezed shut in pride. Generated in the
build session; one clear comic idea, readable at a glance.

`main.py` (standard library only, no network) validates the shipped
1024x1024 JPEG against the gate (whole file, at most 1 MiB) and
writes it byte for byte to `/output/entry.png`, identically on every
run.

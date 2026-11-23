#!/usr/bin/env python3
"""P256: Repair one omitted case in a digital catalogue's source-order map.

This is conditional E1 catalogue alignment, NOT sighting a Ming woodblock page.
Global scan #193 left = first chart. Later scans have right then left charts.
"""
ORIGINAL_FIRST_ID = 41
ORIGINAL_LAST_ID = 153
ORIGINAL_COUNT = ORIGINAL_LAST_ID - ORIGINAL_FIRST_ID + 1
assert ORIGINAL_COUNT == 113

# The website's pinned "子产之命" record is missing from its linear list.
# Stable source article IDs: 冉求 23292, 子产 23293, 苏丞相 23294.
ARTICLE_IDS = {"冉求": 23292, "子产": 23293, "苏丞相": 23294}
assert list(ARTICLE_IDS.values()) == [23292, 23293, 23294]
OMITTED_INSERT_AFTER_ORDINAL = 7
CORRECTED_COUNT = ORIGINAL_COUNT + 1
assert CORRECTED_COUNT == 114

def image_slot(ordinal):
    assert ordinal >= 1
    if ordinal == 1:
        return 193, "L"
    return 193 + ordinal // 2, "R" if ordinal % 2 == 0 else "L"

def corrected_ordinal(catalogue_link_no):
    original_ordinal = catalogue_link_no - ORIGINAL_FIRST_ID + 1
    # Inserting chart #8 displaces original #8 and all later catalogue rows.
    return original_ordinal + (original_ordinal > OMITTED_INSERT_AFTER_ORDINAL)

checks = [
    ("孔仲尼", 41, 1, (193, "L")),
    ("子路", 42, 2, (194, "R")),
    ("颜亚圣", 43, 3, (194, "L")),
    ("苏丞相", 48, 9, (197, "L")),
    ("进士B阴男金四", 138, 99, (242, "L")),
    ("举人", 139, 100, (243, "R")),
    ("进士A阳男木三", 140, 101, (243, "L")),
    ("纳粟", 141, 102, (244, "R")),
    ("张侍郎", 153, 114, (250, "R")),
]
assert image_slot(8) == (197, "R")  # 子产 inserted here
for name, old_idx, ordinal, expected in checks:
    gotordinal = corrected_ordinal(old_idx)
    got_slot = image_slot(gotordinal)
    assert (gotordinal, got_slot) == (ordinal, expected), (name, gotordinal, got_slot)
    print(name, f"old_web_link_index={old_idx}", f"corrected_chart_ordinal={gotordinal}",
          f"global_scan={got_slot[0]}", f"half={got_slot[1]}")

# Endpoint closure: an exactly-one-record omission makes last image+half agree.
assert image_slot(ORIGINAL_COUNT) == (249, "L")
assert image_slot(CORRECTED_COUNT) == (250, "R")
# Right-to-left charts physically on an image and end boundary.
assert [image_slot(i) for i in (98, 99, 100, 101, 102)] == [
    (242, "R"), (242, "L"), (243, "R"), (243, "L"), (244, "R")]
print("TEST PASS: 113 regular entries + 子产 = 114; no-gap old endpoint 249L, corrected 250R.")
print("CONDITIONAL prediction: B=242L, A=243L; target source pixels not obtained.")
print("Evidence E1 index=PASS; E2 site IDs=verified; S1_A=0 S1_B=0 E3=0 E4=0 E5=OPEN")

#!/usr/bin/env python3
"""P74 machine-readable gate: catalog vs manifest vs image transcription."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Access:
    catalogue: bool
    manifest: bool
    image: bool
    legible_transcription: bool
    def verify(self):
        assert not self.legible_transcription or self.image
        assert not self.image or self.manifest
        assert not self.manifest or self.catalogue
shimoura=Access(True,False,False,False)
kyoto_kyowa=Access(True,True,False,False)
related_shukuyo=Access(True,False,False,False)
for item in (shimoura,kyoto_kyowa,related_shukuyo):
    item.verify()
assert not shimoura.image and not kyoto_kyowa.image
def q_slot(month, day):
    return 30*(month-1)+(day-1)
assert q_slot(9,2)-q_slot(8,17)==15
print("PASS: witnessed access grades; P69 double-zero stays unresolved")

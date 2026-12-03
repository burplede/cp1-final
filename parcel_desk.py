"""STUDENT-DESIGNED CLASS: Campus Parcel Pickup Desk.

Design and implement the class ParcelDesk completely on your own.
No class, attribute or method skeleton is supplied in this file.

Required public interface (see exam handout and test_system.py):

    ParcelDesk()
    register(tracking_id: str, owner: str) -> Parcel
    find(tracking_id: str) -> Parcel
    pending_for(owner: str) -> list[str]
    pickup(tracking_id: str, owner: str) -> str
    history() -> list[str]
    __len__() -> int

Receipts are strings such as "Receipt #1: PK-10 (Mali)".
No PickupRecord class exists in this revised two-class exam.

You may import Parcel from parcel.py and choose your own private data
structures, validation, and helper methods.  Do not edit test_system.py.
"""

# Write the entire ParcelDesk class below.
from parcel import Parcel


class ParcelDesk:
    def __init__(self):
        tracking_id = tracking_id.strip()
        owner = owner.strip()

        if not isinstance(self, Parcel):
            raise TypeError()
        if tracking_id == "" or owner == "":
            raise ValueError("tracking_id and owner must be nonempty strings")
        self._tracking_id = tracking_id
        self._owner = owner
        self._collected = False
        ...
    def register(self, tracking_id: str, owner: str):
        return Parcel(tracking_id, owner)
    def find(self, tracking_id: str) -> Parcel:
        try:
            return Parcel(tracking_id, self._owner)
        except KeyError:
            return "Not found"
    def pending_for(self, owner: str) -> list[str]:
        return Parcel(self._tracking_id, owner)
    def pickup(self, tracking_id: str, owner: str) -> str:
        try:
            Parcel(tracking_id, owner).collected
        except KeyError:
            return "Wrong owner or already collected"
    def history(self) -> list[str]:
            return list[Parcel]
    def __len__(self) -> int:
        return len(self)
    
    
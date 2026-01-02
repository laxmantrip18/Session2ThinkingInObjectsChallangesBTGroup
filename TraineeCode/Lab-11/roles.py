from enum import IntEnum

class Roles(IntEnum):
    """
    Enum for Roles. 
    Inheriting from IntEnum allows these to be compared directly with integers 
    (e.g., if user types '1', it matches DEVELOPER).
    """
    DEVELOPER = 1
    TEST_ENGINEER = 2
    SR_DEVELOPER = 3
    DESIGNER = 4
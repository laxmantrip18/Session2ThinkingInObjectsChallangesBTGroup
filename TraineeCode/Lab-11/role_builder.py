from roles import Roles

class RoleBuilder:
    """
    Private data member: List of Role Descriptions
    Index 0 is UNDEFINED to align 1-based Role IDs with list indices
    """
    ROLES = ["UNDEFINED", "DEVELOPER", "TEST_ENGINEER", "SR_DEVELOPER", "DESIGNER"]

    """
    Method to get role description for a given role id
    """
    @staticmethod
    def get_role_description(role_id):
        if role_id is None or role_id < Roles.DEVELOPER or role_id > Roles.DESIGNER:
            return RoleBuilder.ROLES[0] 
        
        return RoleBuilder.ROLES[role_id]
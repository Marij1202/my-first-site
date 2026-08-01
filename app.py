def check_user_access(age: int, is_admin: bool) -> str:
    if is_admin:
        return "Full Access"
    
    if age >= 18:
        return "User Access"
    else:
        return "Denied"
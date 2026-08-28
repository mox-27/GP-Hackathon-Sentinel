from fastapi import Header, HTTPException, status, Depends
from typing import Optional, Dict

def get_current_user(authorization: Optional[str] = Header(None)) -> Dict[str, str]:
    """
    Mock authentication dependency.
    Expects header: `Authorization: Bearer <ROLE>`
    Roles: ADMIN, INVESTIGATOR, OPERATOR, VIEWER
    """
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated. Provide 'Authorization: Bearer <ROLE>'",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    parts = authorization.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    role = parts[1].upper()
    valid_roles = {"ADMIN", "INVESTIGATOR", "OPERATOR", "VIEWER"}
    if role not in valid_roles:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Invalid role token. Valid roles: {valid_roles}",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    return {"user_id": f"mock-{role.lower()}", "role": role}

def require_role(allowed_roles: list[str]):
    """
    Dependency generator for RBAC.
    """
    def role_checker(user: dict = Depends(get_current_user)):
        if user["role"] not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Operation not permitted. Required one of: {allowed_roles}",
            )
        return user
    return role_checker

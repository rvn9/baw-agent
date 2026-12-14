import json
from pathlib import Path
from typing import Any, Dict, List, Optional

DEFAULT_EMPLOYEE_DATA_PATH = (
    Path(__file__).resolve().parent.parent / "data" / "json" / "employee.json"
)


def load_json_data() -> Dict[str, Any]:
    """Load and return raw employee data from the JSON file.

    Returns:
        A dictionary containing workshop metadata and the list of employees
        under the ``employees`` key.

    Raises:
        FileNotFoundError: If the target JSON file does not exist.
        json.JSONDecodeError: If the file does not contain valid JSON.
    """
    with DEFAULT_EMPLOYEE_DATA_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def get_employee(
    employee_name: Optional[str] = None,
    employee_id: Optional[str] = None,
    position: Optional[str] = None,
    employment_status: Optional[str] = None,
) -> Dict[str, Any]:
    """Retrieve workshop employee records, optionally filtered for AI agent use.

    Args:
        employee_name: Optional case-insensitive search term matched against
            ``employee_id``, ``name``, ``position``, ``specialization``, and
            ``domicile``.
        employee_id: Optional exact employee ID (e.g., ``"EMP-001"``).
        position: Optional role filter (e.g., ``"Kepala Mekanik"``,
            ``"Mekanik"``, ``"Admin"``).
        employment_status: Optional employment status filter (e.g., ``"Tetap"``,
            ``"Kontrak"``).

    Returns:
        A dictionary containing ``last_updated`` and the matched ``employees``
        list.
    """
    data = load_json_data()
    employees: List[Dict[str, Any]] = data.get("employees", [])

    id_filter = (
        employee_id.strip().lower()
        if employee_id and employee_id.strip()
        else None
    )
    role_filter = (
        position.strip().lower() if position and position.strip() else None
    )
    status_filter = (
        employment_status.strip().lower()
        if employment_status and employment_status.strip()
        else None
    )
    search_filter = (
        employee_name.strip().lower()
        if employee_name and employee_name.strip()
        else None
    )

    filtered: List[Dict[str, Any]] = []
    for emp in employees:
        if id_filter and str(emp.get("employee_id") or "").lower() != id_filter:
            continue
        if role_filter and role_filter not in str(emp.get("position") or "").lower():
            continue
        if (
            status_filter
            and status_filter not in str(emp.get("employment_status") or "").lower()
        ):
            continue
        if search_filter:
            searchable = " ".join(
                str(emp.get(field) or "")
                for field in (
                    "employee_id",
                    "name",
                    "position",
                    "specialization",
                    "domicile",
                )
            ).lower()
            if search_filter not in searchable:
                continue
        filtered.append(emp)

    return {
        "last_updated": data.get("last_updated"),
        "employees": filtered,
    }


GET_EMPLOYEES_TOOL: Dict[str, Any] = {
    "type": "function",
    "function": {
        "name": "get_employees",
        "description": (
            "Get employee data for Bengkel Maju Jaya Motor, including ID, name, "
            "position, salary, leave balance, employment status, "
            "specialization, phone number, and domicile. Call with no arguments "
            "to list all employees, or pass filters to narrow results."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "employee_name": {
                    "type": "string",
                    "description": (
                        "Case-insensitive keyword to search across employee ID, "
                        "name, position, specialization, or domicile."
                    ),
                },
                "employee_id": {
                    "type": "string",
                    "description": "Exact employee ID, e.g. 'EMP-001'.",
                },
                "position": {
                    "type": "string",
                    "description": (
                        "Filter by role/position, e.g. 'Kepala Mekanik', "
                        "'Mekanik', or 'Admin'."
                    ),
                },
                "employment_status": {
                    "type": "string",
                    "description": "Filter by employment status: 'Tetap' or 'Kontrak'.",
                },
            },
            "additionalProperties": False,
        },
    },
}

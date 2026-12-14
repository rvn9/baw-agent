import json
from pathlib import Path
from typing import Any, Dict, List, Optional

DEFAULT_PRODUCT_DATA_PATH = (
    Path(__file__).resolve().parent.parent / "data" / "json" / "product.json"
)


def load_json_data() -> Dict[str, Any]:
    """Load and return raw product data from the JSON file.

    Returns:
        A dictionary containing workshop metadata and the list of products
        under the ``products`` key.

    Raises:
        FileNotFoundError: If the target JSON file does not exist.
        json.JSONDecodeError: If the file does not contain valid JSON.
    """
    with DEFAULT_PRODUCT_DATA_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def _normalize_filter(value: Optional[str]) -> Optional[str]:
    """Return a stripped lowercase filter string, or None when empty."""
    if value and value.strip():
        return value.strip().lower()
    return None


def _matches_fitment_entry(
    entry: Dict[str, Any],
    generation: Optional[str],
    model: Optional[str],
    engine_code: Optional[str],
    year: Optional[int],
) -> bool:
    """Return True if a single fitment entry satisfies all provided criteria."""
    if generation and str(entry.get("generation") or "").strip().lower() != generation:
        return False
    if model and model not in str(entry.get("model") or "").strip().lower():
        return False
    if engine_code:
        codes = [str(code).strip().lower() for code in (entry.get("engine_codes") or [])]
        if not any(engine_code in code for code in codes):
            return False
    if year is not None:
        year_from = entry.get("year_from")
        year_to = entry.get("year_to")
        if year_from is not None and year < year_from:
            return False
        if year_to is not None and year > year_to:
            return False
    return True


def get_products(
    product_name: Optional[str] = None,
    product_code: Optional[str] = None,
    generation: Optional[str] = None,
    model: Optional[str] = None,
    engine_code: Optional[str] = None,
    year: Optional[int] = None,
    is_universal: Optional[bool] = None,
) -> Dict[str, Any]:
    """Retrieve workshop product inventory, optionally filtered for AI agent use.

    Args:
        product_name: Optional case-insensitive keyword matched against
            ``product_name`` (e.g., ``"oli"``, ``"rem"``, ``"kampas"``,
            ``"filter"``, ``"aki"``, ``"busi"``).
        product_code: Optional exact product code (e.g., ``"PRD-001"``).
        generation: Optional BMW chassis/generation code (e.g., ``"E36"``,
            ``"E46"``, ``"E90"``, ``"F30"``).
        model: Optional BMW model/type (e.g., ``"320i"``, ``"318i"``, ``"520i"``).
        engine_code: Optional BMW engine code (e.g., ``"M52B20"``, ``"M54B22"``,
            ``"N46B20"``).
        year: Optional vehicle production year matched against ``year_from`` and
            ``year_to`` (inclusive; ``null`` bounds match any year).
        is_universal: Optional exact filter on ``is_universal``. When vehicle
            fitment filters are provided without ``is_universal=False``,
            universal products (``is_universal: true``) are also included.

    Returns:
        A dictionary containing ``last_updated``, ``total`` matched count,
        and ``products`` list.
    """
    data = load_json_data()
    products: List[Dict[str, Any]] = data.get("products", [])

    name_filter = _normalize_filter(product_name)
    code_filter = _normalize_filter(product_code)
    gen_filter = _normalize_filter(generation)
    model_filter = _normalize_filter(model)
    engine_filter = _normalize_filter(engine_code)
    has_fitment_filter = any(
        value is not None for value in (gen_filter, model_filter, engine_filter, year)
    )

    filtered: List[Dict[str, Any]] = []
    for item in products:
        if code_filter and str(item.get("product_code") or "").lower() != code_filter:
            continue
        if name_filter and name_filter not in str(item.get("product_name") or "").lower():
            continue

        item_universal = bool(item.get("is_universal"))
        if is_universal is not None and item_universal != is_universal:
            continue

        if has_fitment_filter and not item_universal:
            fitments: List[Dict[str, Any]] = item.get("fitment") or []
            if not any(
                _matches_fitment_entry(
                    entry, gen_filter, model_filter, engine_filter, year
                )
                for entry in fitments
            ):
                continue

        filtered.append(item)

    return {
        "last_updated": data.get("last_updated"),
        "total": len(filtered),
        "products": filtered,
    }


GET_PRODUCTS_TOOL: Dict[str, Any] = {
    "type": "function",
    "function": {
        "name": "get_products",
        "description": (
            "Get product inventory data for Bengkel Maju Jaya Motor, including "
            "product code, name, category, brand, unit, stock quantity, prices, "
            "storage location, description, is_universal flag, and BMW vehicle "
            "fitment (generation, model, engine_codes, year_from, year_to, notes). "
            "Products with is_universal=true apply to all vehicle types and are "
            "automatically included when filtering by BMW fitment unless "
            "is_universal=false is specified."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "product_name": {
                    "type": "string",
                    "description": (
                        "Product name such as oli, rem, kampas, filter, aki, busi, dll"
                    ),
                },
                "product_code": {
                    "type": "string",
                    "description": "Exact product code, e.g. 'PRD-001'.",
                },
                "generation": {
                    "type": "string",
                    "description": "BMW chassis/generation code, e.g. 'E36', 'E46', 'E90', 'F30'.",
                },
                "model": {
                    "type": "string",
                    "description": "BMW car model/type, e.g. '320i', '318i', '325i', '520i'.",
                },
                "engine_code": {
                    "type": "string",
                    "description": "BMW engine code, e.g. 'M52B20', 'M54B22', 'N46B20'.",
                },
                "year": {
                    "type": "integer",
                    "description": "BMW production year to check fitment range, e.g. 1997 or 2003.",
                },
                "is_universal": {
                    "type": "boolean",
                    "description": (
                        "Filter for universal parts (true) or vehicle-specific parts (false)."
                    ),
                },
            },
            "additionalProperties": False,
        },
    },
}

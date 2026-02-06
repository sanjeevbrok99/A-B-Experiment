import hashlib


def assign_variant(user_id: str, experiment_name: str, variants: dict) -> str:
    """
    Deterministically assigns user to variant using hashing.
    """

    # Create unique hash input
    key = f"{user_id}:{experiment_name}"

    hash_value = int(hashlib.sha256(key.encode()).hexdigest(), 16)

    total_weight = sum(variants.values())
    bucket = hash_value % total_weight

    cumulative = 0

    for variant, weight in variants.items():
        cumulative += weight
        if bucket < cumulative:
            return variant

    # fallback
    return list(variants.keys())[0]

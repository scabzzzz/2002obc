def temp_display_f_or_c(f_deg: int, use_c: bool) -> str:
    if use_c:
        c = round((f_deg - 32) * 5 / 9)
        return f"{c}°C"
    return f"{f_deg}°F"

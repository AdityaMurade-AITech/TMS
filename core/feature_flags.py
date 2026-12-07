def get_enabled_modules(role, fleet_tier):
    if role == "Driver":
        return ["driver_trip"]
    base = ["khata", "trips", "udhaar", "vehicles"]
    if fleet_tier != "1–3 Trucks":
        base.append("salary_gst")
    return base
  

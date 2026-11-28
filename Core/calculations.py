def calc_trip_financials(freight, diesel, other_exp, paid, gst_type="0%"):
    freight = float(freight or 0)
    diesel = float(diesel or 0)
    other_exp = float(other_exp or 0)
    paid = float(paid or 0)

    if "12%" in gst_type:
        gst_amt = round(freight * 0.12, 2)
        total_bill = freight + gst_amt
    elif "5%" in gst_type:
        gst_amt = round(freight * 0.05, 2)
        total_bill = freight
    else:
        gst_amt = 0.0
        total_bill = freight

    due = max(0.0, total_bill - paid)
    net_profit = freight - (diesel + other_exp)
    return gst_amt, total_bill, due, net_profit

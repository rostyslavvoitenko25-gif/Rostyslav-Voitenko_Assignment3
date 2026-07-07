deposit_account = {
    "client_id": "C1025",
    "balance": 5000.0,
    "currency": "UAH",
    "interest_rate": 0.08,  # 8% річних
    "is_active": True
}

interest_earned = deposit_account["balance"] * deposit_account["interest_rate"]
deposit_account["balance"] += interest_earned
deposit_account["last_update_type"] = "interest accrual"
deposit_account["is_active"] = False
print(deposit_account)

usd_rate = 41.0
deposit_account["exchange_rate"] = usd_rate
deposit_account["balance_in_usd"] = round(deposit_account["balance"] / usd_rate, 2)
print(deposit_account)
import requests

def convert_currency(amount, from_currency, to_currency):
    url = "https://api.frankfurter.app/latest"

    params = {
        "amount": amount,
        "from": from_currency,
        "to": to_currency
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        converted_amount = data["rates"][to_currency]

        print("\n--- Currency Conversion ---")
        print(f"{amount:.2f} {from_currency} = {converted_amount:.2f} {to_currency}")
        print(f"Exchange Rate Date: {data['date']}")

    except requests.exceptions.RequestException:
        print("Unable to connect to the currency API.")

    except KeyError:
        print("Invalid currency code or unexpected API response.")


print("Currency Converter")

try:
    amount = float(input("Enter amount: "))
    from_currency = input("From currency (e.g. USD): ").upper()
    to_currency = input("To currency (e.g. INR): ").upper()

    convert_currency(amount, from_currency, to_currency)

except ValueError:
    print("Please enter a valid amount.")
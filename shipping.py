#shipping method program

def ground_shipping(weight: float) -> float:
    flat = 20.00
    if weight <= 2 :
        cost = 1.50
    elif weight <= 6 : 
        cost = 3.00
    elif weight <= 10 : 
        cost = 4.00
    else : 
        cost = 4.75
    
    return flat + cost * weight



def ground_shipping_premium() -> float: 
    #flat price regardless of weight
    return 125.00


def drone_shipping(weight : float) -> float:
    flat = 0
    if weight <= 2: 
        cost = 4.50
    elif weight <= 6: 
        cost = 9.00
    elif weight <= 10: 
        cost = 12.00
    else :
        cost = 14.25 
    
    return weight * cost

#currency format

def format_usd(amount: float) -> str:
    return f"${amount:, .2f}"

def cheapest_shipping(weight: float) -> str:
    ground = ground_shipping(weight)
    drone = drone_shipping(weight)
    premium = ground_shipping_premium()

    cheapest = min(ground, drone, premium)

    if cheapest == ground:
        method = "Ground Shipping"
    elif cheapest == drone:
        method = "Drone Shipping"
    else:
        method = "Ground Shipping Premium"

    return f"Cheapest option is {method} at ${cheapest:.2f}"

def main():
    try:
        weight = float(input("Enter the package weight (in pounds): "))
        print(f"Ground Shipping: ${ground_shipping(weight):.2f}")
        print(f"Drone Shipping: ${drone_shipping(weight):.2f}")
        print(f"Ground Shipping Premium: ${ground_shipping_premium():.2f}")
        print(cheapest_shipping(weight))
    except ValueError:
        print("Invalid input. Please enter a number.")

if __name__ == "__main__":
    main()


from src.stats import (
    contingency_max,
    cost_per_cuft,
    max_operating_depth,
    total_cuft,
    total_oxygen,
)

#move these to json file for input to help with testing/implementation
size = 80
max_pressure = 2400
request = 32

o2_to_add = total_oxygen(request, max_pressure)

air_to_add = max_pressure - o2_to_add
source_used = total_cuft(o2_to_add, max_pressure, size)


source_cost = cost_per_cuft(120, 50) * source_used ##cost is bulk tank size and price to fill
customer_total = source_cost * 1.5 ##user markup

source_used = format(source_used, '.2f')
source_cost = format(source_cost, '.2f')
customer_total = format(customer_total, '.2f')
mod_04 = max_operating_depth(request)
mod_06 = contingency_max(request)


print()
print("*"*39+"GAS BLEND REQUIREMENTS"+"*"*39)
print(f"Add {o2_to_add} psi to the tank")
print(f"Add {air_to_add} psi of clean air to top off the mixture")
print(f"Once the tank has cooled, please validate O2 percent is {request}")
print("*"*100)
print()
print("*"*39+"CUSTOMER PRINTOUT"+"*"*44)
print(f"Total gas used is: {source_used} cuft")
print(f"Percent filled to: {request}")
print(f"Max Operating Depth(assuming a PPO2 of 1.4): {mod_04}ft")
print(f"Contingency Depth(assuming a PPO2 of 1.6): {mod_06}ft")
print(f"Total Cost to the customer is: ${customer_total}")
print("*"*100)

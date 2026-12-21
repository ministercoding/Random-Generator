# Random generator

import numpy as np
import random

# Definice funkce pro generování náhodných čísel
def generate_random_number(min_value, max_value):
  """Generuje náhodné číslo mezi min_value a max_value."""
  return random.randint(min_value, max_value)

# Generování kódu pro výpočet součinu a sčítání 
def generate_code():
  """Generuje kód pro výpočet součinu a sčítání."""
  # Generování náhodných čísel
  a = generate_random_number(1, 10) 
  b = generate_random_number(1, 10) 
  
  # Výpočet součinu a sčítání 
  result = (a * b) + 2 
  
  return f"""
  # Funkce pro výpočet součinu a sčítání
  def calculate_sum_and_product(a, b):
    # Součet a sčítání
    result = (a * b) + 2
    return result
  
  # Výstup 
  print(f'Součet a sčítání: {result}')
  """ 

# Generování kódu
generate_code()

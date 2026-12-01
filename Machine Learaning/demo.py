import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

house_size = [500, 800, 1000, 1200, 1500,
              1800, 2000, 2200, 2500, 3000]

house_price = [1500000, 2400000, 3000000, 3600000,
               4500000, 5400000, 6000000, 6600000,
               7500000, 9000000]

size=np.array(house_size)
price=np.array(house_price)

df=pd.DataFrame({'Size': size, 'Price': price})
print(df)

average_of_house_size=np.mean(size)
average_of_house_price=np.mean(price)

lowest_house_price=np.min(price)
highest_house_price=np.max(price)

print("Average House Size:", average_of_house_size)
print("Average House Price:", average_of_house_price)       
print("Lowest House Price:", lowest_house_price)
print("Highest House Price:", highest_house_price)

plt.plot(size, price)
plt.title("House Size vs Price")
plt.xlabel("House Size")
plt.ylabel("House Price")
plt.show()

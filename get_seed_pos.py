#%%
import numpy as np
import pandas as pd
import os, warnings
import matplotlib.pyplot as plt
warnings.filterwarnings("ignore", category=RuntimeWarning)

# Modify these three settings below based on desired upgrade type
mod_type = "UP"
name = "LAUN"
last_roll = np.array([50, 13, 14, 1])


file = f"{mod_type}_{name}4.parquet"
file2 = f"{mod_type}_{name}X.parquet"

folders = ["AlienShip", "AllShipsExceptAlien", "Exocraft", "Freighter", "Mech", "Product", "Submarine", "Suit", "Weapon"]

matches = []
for folder in folders:
    files = os.listdir(folder)
    if file in files:
        matches.append(f"{folder}/{file}")
    if file2 in files:
        matches.append(f"{folder}/{file2}")

df = pd.read_parquet(matches[0])
df2 = pd.read_parquet(matches[1])

n_items = df.columns.to_list().index("Name (en)")-3

for n in range (n_items):
    print(df.columns[n+3])
    print(np.max(df[df.columns[n+3]]))

fig, ax = plt.subplots(n_items, 1, figsize=(10, 4*n_items))
for n in range(n_items):
    ax[n].set_title(df.columns[n+3])
    data = df[df.columns[n+3]].to_numpy()
    data = data[~np.isnan(data)]
    ax[n].hist(data, bins=100, label='S upgrade')

    data2 = df2[df2.columns[n+3]].to_numpy()
    data2 = data2[~np.isnan(data2)]
    ax[n].hist(data2, bins=100, alpha=0.5, label='X upgrade')
    ax[n].legend()
plt.show()
#%%

# print(df.iloc[0])

seeds = df[df.columns[0]].to_numpy()
perfsingle = df[df.columns[1]].to_numpy()
perfcomp = df[df.columns[2]].to_numpy()
c1 = df[df.columns[3]].to_numpy()
c2 = df[df.columns[4]].to_numpy()
c3 = df[df.columns[5]].to_numpy()
c4 = df[df.columns[6]].to_numpy()

# Stack into one array
data = np.stack((seeds, c1, c2, c3, c4), dtype=np.int32, casting='unsafe')


mask = data != -2147483648
data = np.where(mask, data, 0)

for n in range(4):
    print(np.max(data[n+1, :]))

cols = np.arange(1, 1 + len(last_roll))
diff = np.abs(data[cols] - last_roll[:, None])

exact = diff.sum(axis=0) == 0
one_step = (diff.sum(axis=0) == 1) & ((diff == 1).sum(axis=0) == 1)

mask = exact | one_step

data = data[:, mask]
seed_pos = np.where(mask)[0][0]
print(seed_pos)

print(perfsingle[seed_pos])
print(perfcomp[seed_pos])

# for i in range(20):
#     print(data[:, seed_pos + i])





import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import os
import seaborn as sns



#direct in data

filedir = '/Users/haydengourley/Desktop/Bonneville Dam Data Analysis/'

file1=filedir + '2000 monthly data.csv'
file2=filedir + '2001 monthly data.csv'
file3=filedir + '2002 monthly data.csv'
file4=filedir + '2003 monthly data.csv'
file5=filedir + '2004 monthly data.csv'
file6=filedir + '2005 monthly data.csv'
file7=filedir + '2006 monthly data.csv'
file8=filedir + '2007 monthly data.csv'
file9=filedir + '2008 monthly data.csv'
file10=filedir + '2009 monthly data.csv'
file11=filedir + '2010 monthly data.csv'
file12=filedir + '2011 monthly data.csv'
file13=filedir + '2012 monthly data.csv'
file14=filedir + '2013 monthly data.csv'
file15=filedir + '2014 monthly data.csv'
file16=filedir + '2015 monthly data.csv'
file17=filedir + '2016 monthly data.csv'
file18=filedir + '2017 monthly data.csv'
file19=filedir + '2018 monthly data.csv'
file20=filedir + '2019 monthly data.csv'
file21=filedir + '2020 monthly data.csv'
file22=filedir + '2021 monthly data.csv'
file23=filedir + '2022 monthly data.csv'
file24=filedir + '2023 monthly data.csv'
file25=filedir + '2024 monthly data.csv'
file26=filedir + '2025 monthly data.csv'


data1=pd.read_csv(file1, skipfooter=10, usecols=range(1,14))
data2=pd.read_csv(file2, skipfooter=10, usecols=range(1,14))
data3=pd.read_csv(file3, skipfooter=10, usecols=range(1,14))
data4=pd.read_csv(file4, skipfooter=10, usecols=range(1,14))
data5=pd.read_csv(file5, skipfooter=10, usecols=range(1,14))
data6=pd.read_csv(file6, skipfooter=10, usecols=range(1,14))
data7=pd.read_csv(file7, skipfooter=10, usecols=range(1,14))
data8=pd.read_csv(file8, skipfooter=10, usecols=range(1,14))
data9=pd.read_csv(file9, skipfooter=10, usecols=range(1,14))
data10=pd.read_csv(file10, skipfooter=10, usecols=range(1,14))
data11=pd.read_csv(file11, skipfooter=10, usecols=range(1,14))
data12=pd.read_csv(file12, skipfooter=10, usecols=range(1,14))
data13=pd.read_csv(file13, skipfooter=10, usecols=range(1,14))
data14=pd.read_csv(file14, skipfooter=10, usecols=range(1,14))
data15=pd.read_csv(file15, skipfooter=10, usecols=range(1,14))
data16=pd.read_csv(file16, skipfooter=10, usecols=range(1,14))
data17=pd.read_csv(file17, skipfooter=10, usecols=range(1,14))
data18=pd.read_csv(file18, skipfooter=10, usecols=range(1,14))
data19=pd.read_csv(file19, skipfooter=10, usecols=range(1,14))
data20=pd.read_csv(file20, skipfooter=10, usecols=range(1,14))
data21=pd.read_csv(file21, skipfooter=10, usecols=range(1,14))
data22=pd.read_csv(file22, skipfooter=10, usecols=range(1,14))
data23=pd.read_csv(file23, skipfooter=10, usecols=range(1,14))
data24=pd.read_csv(file24, skipfooter=10, usecols=range(1,14))
data25=pd.read_csv(file25, skipfooter=10, usecols=range(1,14))
data26=pd.read_csv(file26, skipfooter=10, usecols=range(1,14))




dataALL=pd.concat([data1, data2, data3, data4, data5, data6, data7, data8, data9, data10, data11, data12, data13, data14, data15, data16, data17, data18, data19, data20, data21, data22, data23, data24, data25, data26])

#DROP nan
dataALL = dataALL.dropna(how="all")
dataALL = dataALL.reset_index(drop=True)
## Monthly average passage across all years

monthly_avg = dataALL.drop(columns="Year").groupby("Month").mean()
monthly_avg.to_csv("monthly_averages.csv")
print(monthly_avg) 

#%%
######## Read in Data(Fishery Data)
filedir = '/Users/haydengourley/Desktop/Bonneville Dam Data Analysis'

data = pd.read_csv(os.path.join(filedir, 'TempData.csv'), skipfooter=6, engine='python')

data["date"] = pd.to_datetime(data["year"].astype(str) + "-" + data["mm-dd"], errors="coerce")
data["DOY"] = data["date"].dt.dayofyear

data["DOY"] = pd.to_datetime("2001-" + data["mm-dd"], errors="coerce").dt.dayofyear

data_clean = data.dropna(subset=['value'])

data_clean = data_clean.drop(columns=['mm-dd', 'location', 'parameter', 'datatype', 'unit'])

tempdata = data_clean

#%%

######## Read in Temperature Data
filedir = '/Users/haydengourley/Desktop/Bonneville Dam Data Analysis'

data = pd.read_csv(os.path.join(filedir, 'TempData.csv'), skipfooter=6, engine='python')

data["date"] = pd.to_datetime(data["year"].astype(str) + "-" + data["mm-dd"], errors="coerce")
data["DOY"] = data["date"].dt.dayofyear

data["DOY"] = pd.to_datetime("2001-" + data["mm-dd"], errors="coerce").dt.dayofyear

data_clean = data.dropna(subset=['value'])

data_clean = data_clean.drop(columns=['mm-dd', 'location', 'parameter', 'datatype', 'unit'])

tempdata = data_clean

#%%
##ANNUAL TOTALS
fildir = "/Users/haydengourley/Desktop/Bonneville Dam Data Analysis/"
file = fildir + 'Annual Fish Passage.csv'


data= pd.read_csv(file, skipfooter=11, usecols = range(0, 9))
data.columns = ['Project','Year', 'Chinook', 'Jack Chinook', 'Steelhead', 'Wild Steelhead', 'Sockeye', 'Coho', 'Jack Coho']
data = data.drop(columns=["Project"])

#######
#Annual line plot
fig, ax = plt.subplots(figsize = (10,5))


plotcolumns=data.columns[1:]

for col in plotcolumns: ax.plot(data['Year'], data[col], label = col)

ax.set_xlabel('Year')
ax.set_ylabel('Fish Observed')
ax.set_title('Annual adult passage at Bonneville Dam')
plt.legend()
plt.show()

#%%
import calendar
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

month_map = {
    "January": 1, "February": 2, "March": 3, "April": 4,
    "May": 5, "June": 6, "July": 7, "August": 8,
    "September": 9, "October": 10, "November": 11, "December": 12,
}

# column name in dataALL, colormap, months to show
#Run Timings & Colors
species_info = {
    "Chin":   ("Blues",   range(3, 12)),   # Mar-Nov
    "Coho":      ("Purples", range(8, 13)),   # Aug-Dec
    "Sock":   ("Reds",    range(5, 9)),    # May-Aug
    "Stlhd": ("Greens",  range(6, 13)),   # Jun-Dec
}

def monthly_heatmap(species_col, cmap, run_months):
    df = dataALL[["Year", "Month", species_col]].copy()
    df = df.rename(columns={species_col: "count"})
    df["Month"] = df["Month"].map(month_map)
    df = df[df["Month"].isin(run_months)]
    df = df[(df["Year"] >= 2000) & (df["Year"] <= 2025)]

    # rows = years, columns = months
    grid = df.pivot_table(index="Year", columns="Month",
                          values="count", aggfunc="sum")
    grid = grid.reindex(columns=list(run_months))        # keep month order
    grid = grid.sort_index(ascending=False)              # 2025 on top

    fig, ax = plt.subplots(figsize=(5, 4))
    sns.heatmap(grid, cmap=cmap, ax=ax,
                cbar_kws={"label": "Monthly count"})
    ax.set_xticklabels([calendar.month_abbr[m] for m in run_months],
                       rotation=0)
    ax.set_xlabel("Month")
    ax.set_ylabel("Year")
    ax.set_title(f"{species_col} monthly passage, 2000-2025")
    fig.tight_layout()
    fig.savefig(f"monthly_{species_col}.png", dpi=300)

for sp, (cmap, months) in species_info.items():
    monthly_heatmap(sp, cmap, months)

plt.show()

#%%
#Temperature data compared with Chinook passage couns (FINAL POSTER)
import os
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


sp = "Chin"   # this controls the species 

# 1. Fish: build the date
dataALL = dataALL.dropna(subset=["Year", "Month"])
dataALL["Year"] = dataALL["Year"].astype(int)
dataALL["Month"] = dataALL["Month"].astype(str).str.strip()
dataALL["date"] = pd.to_datetime(dataALL["Year"].astype(str) + "-" + dataALL["Month"] + "-01",
                                 format="%Y-%B-%d")

# 2. Two separate series
annual_temp = data_clean.groupby("year")["value"].mean().rename("temp")
annual_fish = dataALL.groupby("Year")[sp].sum().rename(sp)

annual_temp.index = annual_temp.index.astype(int)
annual_fish.index = annual_fish.index.astype(int)
annual_fish.index.name = "year"

merged = pd.concat([annual_temp, annual_fish], axis=1).sort_index()

fig, ax1 = plt.subplots(figsize=(10, 4))
bars = ax1.bar(merged.index, merged[sp], width=0.8, color="blue", alpha=0.9,
               label=f"{sp} passage (count)")
ax1.set_xlabel("Year")
ax1.set_ylabel(f"{sp} passage (count)")
ax1.yaxis.set_major_formatter(FuncFormatter(lambda x, p: f"{x:,.0f}"))

ax2 = ax1.twinx()
line, = ax2.plot(merged.index, merged["temp"], color="black", linewidth=1.5,
                 marker="o", markersize=4, label="Mean annual temperature (°C)")
ax2.set_ylabel("Mean annual temperature (°C)")

#legend
ax1.legend(handles=[bars, line], loc="upper left", frameon=True)

plt.title(f"Bonneville Dam: Mean Annual Temperature and Chinook Passage")
plt.show()

 #%%
 #Temperature compared with steelhead runs (FINAL POSTER)
import os
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


sp = "Stlhd"   # this controls the species 

# 1. Fish: build the date
dataALL = dataALL.dropna(subset=["Year", "Month"])
dataALL["Year"] = dataALL["Year"].astype(int)
dataALL["Month"] = dataALL["Month"].astype(str).str.strip()
dataALL["date"] = pd.to_datetime(dataALL["Year"].astype(str) + "-" + dataALL["Month"] + "-01",
                                 format="%Y-%B-%d")

# 2. Two separate series; 
annual_temp = data_clean.groupby("year")["value"].mean().rename("temp")
annual_fish = dataALL.groupby("Year")[sp].sum().rename(sp)

annual_temp.index = annual_temp.index.astype(int)
annual_fish.index = annual_fish.index.astype(int)
annual_fish.index.name = "year"

merged = pd.concat([annual_temp, annual_fish], axis=1).sort_index()

fig, ax1 = plt.subplots(figsize=(10, 4))
bars = ax1.bar(merged.index, merged[sp], width=0.8, color="Green", alpha=0.9,
               label=f"{sp} passage (count)")
ax1.set_xlabel("Year")
ax1.set_ylabel(f"{sp} passage (count)")
ax1.yaxis.set_major_formatter(FuncFormatter(lambda x, p: f"{x:,.0f}"))

ax2 = ax1.twinx()
line, = ax2.plot(merged.index, merged["temp"], color="black", linewidth=1.5,
                 marker="o", markersize=4, label="Mean annual temperature (°C)")
ax2.set_ylabel("Mean annual temperature (°C)")

#legend
ax1.legend(handles=[bars, line], loc="upper left", frameon=True)

plt.title("Bonneville Dam: Mean Annual Temperature and Steelhead Passage")
plt.show()
 
#%%
#temperature compared with Sockeye Runs (FINAL POSTER)
import os
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


sp = "Sock"   # this controls the species 

# 1. Fish: build the date
dataALL = dataALL.dropna(subset=["Year", "Month"])
dataALL["Year"] = dataALL["Year"].astype(int)
dataALL["Month"] = dataALL["Month"].astype(str).str.strip()
dataALL["date"] = pd.to_datetime(dataALL["Year"].astype(str) + "-" + dataALL["Month"] + "-01",
                                 format="%Y-%B-%d")

# 2. Two separate series; neither overwrites data_clean or dataALL
annual_temp = data_clean.groupby("year")["value"].mean().rename("temp")
annual_fish = dataALL.groupby("Year")[sp].sum().rename(sp)

annual_temp.index = annual_temp.index.astype(int)
annual_fish.index = annual_fish.index.astype(int)
annual_fish.index.name = "year"

merged = pd.concat([annual_temp, annual_fish], axis=1).sort_index()

fig, ax1 = plt.subplots(figsize=(10, 4))
bars = ax1.bar(merged.index, merged[sp], width=0.8, color="Red", alpha=0.9,
               label=f"{sp} passage (count)")
ax1.set_xlabel("Year")
ax1.set_ylabel(f"{sp} passage (count)")
ax1.yaxis.set_major_formatter(FuncFormatter(lambda x, p: f"{x:,.0f}"))

ax2 = ax1.twinx()
line, = ax2.plot(merged.index, merged["temp"], color="black", linewidth=1.5,
                 marker="o", markersize=4, label="Mean annual temperature (°C)")
ax2.set_ylabel("Mean annual temperature (°C)")

#Legend
ax1.legend(handles=[bars, line], loc="upper left", frameon=True)

plt.title("Bonneville Dam: Mean Annual Temperature and Sockeye Passage")
plt.show()

#%%
#Temperature compared with Coho Runs (FINAL POSTER)
import os
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


sp = "Coho"   # change this to switch species

# 1. Fish: build the date
dataALL = dataALL.dropna(subset=["Year", "Month"])
dataALL["Year"] = dataALL["Year"].astype(int)
dataALL["Month"] = dataALL["Month"].astype(str).str.strip()
dataALL["date"] = pd.to_datetime(dataALL["Year"].astype(str) + "-" + dataALL["Month"] + "-01",
                                 format="%Y-%B-%d")

# 2. Two separate series; neither overwrites data_clean or dataALL
annual_temp = data_clean.groupby("year")["value"].mean().rename("temp")
annual_fish = dataALL.groupby("Year")[sp].sum().rename(sp)

annual_temp.index = annual_temp.index.astype(int)
annual_fish.index = annual_fish.index.astype(int)
annual_fish.index.name = "year"

merged = pd.concat([annual_temp, annual_fish], axis=1).sort_index()

fig, ax1 = plt.subplots(figsize=(10, 4))
bars = ax1.bar(merged.index, merged[sp], width=0.8, color="Purple", alpha=0.9,
               label=f"{sp} passage (count)")
ax1.set_xlabel("Year")
ax1.set_ylabel(f"{sp} passage (count)")
ax1.yaxis.set_major_formatter(FuncFormatter(lambda x, p: f"{x:,.0f}"))

ax2 = ax1.twinx()
line, = ax2.plot(merged.index, merged["temp"], color="black", linewidth=1.5,
                 marker="o", markersize=4, label="Mean annual temperature (°C)")
ax2.set_ylabel("Mean annual temperature (°C)")

#legend
ax1.legend(handles=[bars, line], loc="upper left", frameon=True)

plt.title("Bonneville Dam: Mean Annual Temperature and Coho Passage")
plt.show()

#%%
###All species in individaul figures (FINAL POSTER)
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

fmt = FuncFormatter(lambda x, _: f"{x/1000:,.0f}k")
d = data.sort_values("Year")

def passage_plot(lines, title, filename):
    """lines = list of (series, color, label)"""
    fig, ax = plt.subplots(figsize=(5, 2.2))
    for y, color, label in lines:
        ax.plot(d["Year"], y, color=color, linewidth=2, label=label)
    ax.set_xlim(1938, 2025)
    ax.yaxis.set_major_formatter(fmt)
    ax.grid(axis="y", color="lightgray", linewidth=0.8)
    ax.set_xlabel("Year")
    ax.set_ylabel("Fish counted")
    ax.set_title(title)
    if len(lines) > 1:
        ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(filename, dpi=300)

passage_plot([(d["Chinook"], "navy", "Adult"),
              (d["Jack Chinook"], "cornflowerblue", "Jack")],
             "Chinook", "adult_Chinook.png")

passage_plot([(d["Coho"], "indigo", "Adult"),
              (d["Jack Coho"], "mediumorchid", "Jack")],
             "Coho", "adult_Coho.png")

passage_plot([(d["Wild Steelhead"], "darkgreen", "Wild"),
              (d["Steelhead"] - d["Wild Steelhead"], "mediumseagreen", "Hatchery")],
             "Steelhead", "adult_Steelhead.png")

passage_plot([(d["Sockeye"], "firebrick", "Sockeye")],
             "Sockeye", "adult_Sockeye.png")

plt.show()

#%%% 
#JUVENILE DATA SOCKEYE
######## Read in Data
import glob
filedir = '/Users/haydengourley/Desktop/Bonneville Dam Data Analysis/'

filelist=glob.glob(filedir+'Juvenile Sockeye*')
print(filelist)

i=0 #change this to the loop

for i in range (0,len(filelist)):

    file=filelist[i]
    
    datatest=pd.read_csv(file,skipfooter=5)
    
    datatest.columns=['mm/dd','Juvenile Sockeye']
    
    
    fn = os.path.split(file)[1]
    
    fn = fn.split(' ')[2] #makes it so it is the year and .csv
    fn = fn.split('.')[0]
    
    datatest['date'] =datatest['mm/dd'] + ' ' + fn
    
    datatest['DateTimes']=pd.to_datetime(datatest['date'],format='%m/%d %Y')
    
    datatest['DOY'] = datatest['DateTimes'].dt.dayofyear
    
    fn=float(fn)
    
    datatest["Year"] = fn
    
    if i == 0:
        dataALLJSOCK = datatest
        
    else:
        dataALLJSOCK=pd.concat ([dataALLJSOCK, datatest], axis=0)


#%%
#(FINAL POSTER)
import seaborn as sns
import matplotlib.pyplot as plt

month_starts = [1, 32, 60, 91, 121, 152, 182, 213, 244, 274, 305, 335]
month_names = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

pivot_dataALLJSOCK = dataALLJSOCK.pivot(index="Year", columns="DOY", values="Juvenile Sockeye")
pivot_dataALLJSOCK = pivot_dataALLJSOCK.fillna(0).sort_index(ascending=False)
pivot_dataALLJSOCK = pivot_dataALLJSOCK.reindex(columns=range(1, 366), fill_value=0)

plt.figure(figsize=(16, 6))
sns.heatmap(pivot_dataALLJSOCK, cmap="Reds", cbar_kws={"label": "Daily Count"})
plt.xticks([d - 0.5 for d in month_starts], month_names, rotation=0)

plt.title("Juvenile Sockeye 2000-2025")
plt.xlabel("Month")
plt.ylabel("Year")
plt.tight_layout()
plt.show()

#%%
##(FINAL POSTER) Juvenile Steelhead
import glob

######## Read in Data
filedir = '/Users/haydengourley/Desktop/Bonneville Dam Data Analysis/'

filelist=glob.glob(filedir+'Juvenile Steelhead*')
print(filelist)

i=0 #change this to the loop

for i in range (0,len(filelist)):

    file=filelist[i]
    
    datatest=pd.read_csv(file,skipfooter=5)
    
    datatest.columns=['mm/dd','Juvenile Steelhead']
    
    
    fn = os.path.split(file)[1]
    
    fn = fn.split(' ')[2] #makes it so it is the year and .csv
    fn = fn.split('.')[0]
    
         
    datatest['date'] =datatest['mm/dd'] + ' ' + fn
    
    datatest['DateTimes']=pd.to_datetime(datatest['date'],format='%m/%d %Y')
    
    datatest['DOY'] = datatest['DateTimes'].dt.dayofyear
    
    
    fn=float(fn)
    
    datatest["Year"] = fn
    
    if i == 0:
        dataALLSTEEL = datatest
        
    else:
        dataALLSTEEL=pd.concat ([dataALLSTEEL, datatest], axis=0)




#%%

import seaborn as sns
import matplotlib.pyplot as plt

month_starts = [1, 32, 60, 91, 121, 152, 182, 213, 244, 274, 305, 335]
month_names = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

pivot_dataALLSTEEL = dataALLSTEEL.pivot(index="Year", columns="DOY", values="Juvenile Steelhead")
pivot_dataALLSTEEL = pivot_dataALLSTEEL.fillna(0).sort_index(ascending=False)
pivot_dataALLSTEEL= pivot_dataALLSTEEL.reindex(columns=range(1, 366), fill_value=0)

plt.figure(figsize=(16, 6))
sns.heatmap(pivot_dataALLSTEEL, cmap="Greens", cbar_kws={"label": "Daily Count"})
plt.xticks([d - 0.5 for d in month_starts], month_names, rotation=0)

plt.title("Juvenile Steelhead 2000-2025")
plt.xlabel("Month")
plt.ylabel("Year")
plt.tight_layout()
plt.show()

#%%
#(FINAL POSTER) JUVENILE CHINOOK
######## Read in Data
filedir = '/Users/haydengourley/Desktop/Bonneville Dam Data Analysis/'

filelist=glob.glob(filedir+'Juvenile Chinook*')
print(filelist)



i=0 #change this to the loop

for i in range (0,len(filelist)):

    file=filelist[i]
    
    datatest=pd.read_csv(file,skipfooter=5)
    
    datatest.columns=['mm/dd','Juvenile Chinook']
    
    
    fn = os.path.split(file)[1]
    
    fn = fn.split(' ')[2] #makes it so it is the year and .csv
    fn = fn.split('.')[0]
    
      
    datatest['date'] =datatest['mm/dd'] + ' ' + fn
    
    datatest['DateTimes']=pd.to_datetime(datatest['date'],format='%m/%d %Y')
    
    datatest['DOY'] = datatest['DateTimes'].dt.dayofyear
    
    fn=float(fn)
    
    datatest["Year"] = fn
    
    if i == 0:
        dataALLCHIN = datatest
        
    else:
        dataALLCHIN=pd.concat ([dataALLCHIN, datatest], axis=0)


###################



#%%
import seaborn as sns
import matplotlib.pyplot as plt

month_starts = [1, 32, 60, 91, 121, 152, 182, 213, 244, 274, 305, 335]
month_names = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

pivot_dataALLCHIN = dataALLCHIN.pivot(index="Year", columns="DOY", values="Juvenile Chinook")
pivot_dataALLCHIN = pivot_dataALLCHIN.fillna(0).sort_index(ascending=False)
pivot_dataALLCHIN = pivot_dataALLCHIN.reindex(columns=range(1, 366), fill_value=0)

plt.figure(figsize=(16, 6))
sns.heatmap(pivot_dataALLCHIN, cmap="Blues", cbar_kws={"label": "Daily Count"})
plt.xticks([d - 0.5 for d in month_starts], month_names, rotation=0)

plt.title("Juvenile Chinook 2000-2025")
plt.xlabel("Month")
plt.ylabel("Year")
plt.tight_layout()
plt.show()

#%%
######## Read in Data
filedir = '/Users/haydengourley/Desktop/Bonneville Dam Data Analysis/'

filelist=glob.glob(filedir+'Juvenile Coho*')
print(filelist)

i=0 #change this to the loop

for i in range (0,len(filelist)):

    file=filelist[i]
    
    datatest=pd.read_csv(file,skipfooter=5)
    
    datatest.columns=['mm/dd','Juvenile Coho']
    
    
    fn = os.path.split(file)[1]
    
    fn = fn.split(' ')[2] #makes it so it is the year and .csv
    fn = fn.split('.')[0]
    
    
    datatest['date'] =datatest['mm/dd'] + ' ' + fn
    
    datatest['DateTimes']=pd.to_datetime(datatest['date'],format='%m/%d %Y')
    
    datatest['DOY'] = datatest['DateTimes'].dt.dayofyear
  
    
    fn=float(fn)
    
    datatest["Year"] = fn
    
    
    
    
    
    if i == 0:
        dataALLCOHO = datatest
        
    else:
        dataALLCOHO=pd.concat ([dataALLCOHO, datatest], axis=0)




#%%
import seaborn as sns
import matplotlib.pyplot as plt

month_starts = [1, 32, 60, 91, 121, 152, 182, 213, 244, 274, 305, 335]
month_names = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

pivot_dataALLCOHO = dataALLCOHO.pivot(index="Year", columns="DOY", values="Juvenile Coho")
pivot_dataALLCOHO = pivot_dataALLCOHO.fillna(0).sort_index(ascending=False)
pivot_dataALLCOHO = pivot_dataALLCOHO.reindex(columns=range(1, 366), fill_value=0)

plt.figure(figsize=(16, 6))
sns.heatmap(pivot_dataALLCOHO, cmap="Purples", cbar_kws={"label": "Daily Count"})
plt.xticks([d - 0.5 for d in month_starts], month_names, rotation=0)

plt.title("Juvenile Coho 2000-2025")
plt.xlabel("Month")
plt.ylabel("Year")
plt.tight_layout()
plt.savefig("juvenile_coho.png", dpi=300)
plt.show()

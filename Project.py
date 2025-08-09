# Importing Libraries

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
import seaborn as sns
from datetime import datetime



# Page image and title

st.set_page_config(page_title= "Real Estate Sales Dashboard",layout="wide")

st.image('image.jpg')
st.title('Real Estate Sales 2001-2020')


# Read the file

df = pd.read_csv('Real_Estate_Sales_2001-2020_GL.csv')


# Data Cleaning

df.drop_duplicates(inplace = True)



df['Date Recorded'] = pd.to_datetime(df['Date Recorded'])
df['List Year'] = pd.to_numeric(df['List Year'])
df['Serial Number'] = pd.to_numeric(df['Serial Number'])
df['Assessed Value'] = pd.to_numeric(df['Assessed Value'],errors = 'coerce')
df['Sale Amount'] = pd.to_numeric(df['Sale Amount'],errors = 'coerce')
df['Sales Ratio'] = pd.to_numeric(df['Sales Ratio'])
df['Years until sold'] = pd.to_numeric(df['Years until sold'])


df['Serial Number'] = df['Serial Number'].abs()
df['List Year'] = df['List Year'].abs()
df['Assessed Value'] = df['Assessed Value'].abs()
df['Sale Amount'] = df['Sale Amount'].abs()
df['Sales Ratio'] = df['Sales Ratio'].abs()
df['Years until sold'] = df['Years until sold'].abs()


df.fillna({
    'Serial Number' : df['Serial Number'].median(),
    'List Year' : df['List Year'].median(),
    'Date Recorded' : df['Date Recorded'].mode(),
    'Town' : df['Town'].mode(),
    'Address' : df['Address'].mode(),
    'Assessed Value' : df['Assessed Value'].median(),
    'Sale Amount' : df['Sale Amount'].median(),
    'Sales Ratio' : df['Sales Ratio'].median(),
    'Property Type' : df['Property Type'].mode(),
    'Residential Type' : df['Residential Type'].mode(),
    'Years until sold' : df['Years until sold'].median()
})



df = df.dropna() 


# Data Analysis - Insights

Top_5_Real_States = df.groupby('Serial Number')['Sale Amount'].max().sort_values(ascending = False).head(5)
Top_5_Real_States_df = pd.DataFrame({'Top_5_Real_States' : [Top_5_Real_States]})


Top_Real_State = df.groupby('Serial Number')['Sale Amount'].max().idxmax()
Top_Real_State_df = pd.DataFrame({'Top_Real_State' : [Top_Real_State]})


Lowest_5_Real_States = df.groupby('Serial Number')['Sale Amount'].min().sort_values(ascending = False).head(5)
Lowest_5_Real_States_df = pd.DataFrame({'Lowest_5_Real_States' : [Lowest_5_Real_States]})



Highest_5_Twons = df.groupby('Town')['Sale Amount'].sum().sort_values(ascending = False).head(5)
Highest_5_Twons_df = pd.DataFrame({'Highest_5_Twons' : [Highest_5_Twons]})


Lowest_5_Twons = df.groupby('Town')['Sale Amount'].min().sort_values(ascending = False).head(5)
Lowest_5_Twons_df = pd.DataFrame({'Lowest_5_Twons' : [Lowest_5_Twons]})


Top_5_Years = df.groupby('List Year')['Sale Amount'].sum().sort_values(ascending = False).head(5)
Top_5_Years_df = pd.DataFrame({'Top_5_Years' : [Top_5_Years]})


Lowest_5_Years = df.groupby('List Year')['Sale Amount'].min().sort_values(ascending = False).head(5)
Lowest_5_Years_df = pd.DataFrame({'Lowest_5_Years' : [Lowest_5_Years]})


Top_5_Sales_Ratio = df.groupby('Serial Number')['Sales Ratio'].max().sort_values(ascending = False).head(5)
Top_5_Sales_Ratio_df = pd.DataFrame({'Top_5_Sales_Ratio' : [Top_5_Sales_Ratio]})


AVG_Sale_Amount = round(df['Sale Amount'].mean(),2)
AVG_Sale_Amount_df = pd.DataFrame({'AVG_Sale_Amount' : [AVG_Sale_Amount]})


AVG_Sales_Ratio = round(df['Sales Ratio'].mean(),2)
AVG_Sales_Ratio_df = pd.DataFrame({'AVG_Sales_Ratio' : [AVG_Sales_Ratio]})





# Presenting insights

st.subheader("Presenting insights")

Options = ["Higheast 5 Real States in Sales","Lowest 5 Real States in Sales",
"Highest 5 Twons in Sales","Lowest 5 Twons in Sales","Top 5 Years in Sales","Lowest 5 Years in Sales","Top 5 Sales Ratio",
"AVG Sales Amount","AVG Sales Ratio"]



Selected_Option = st.selectbox("Kindly Select An Insight : ", Options,index=0)

match Selected_Option :
    case "Higheast 5 Real States in Sales" :
        st.write(Top_5_Real_States_df)
    case "Lowest 5 Real States in Sales" :
        st.write(Lowest_5_Real_States_df)
    case "Highest 5 Twons in Sales" :
        st.write(Highest_5_Twons_df)
    case "Lowest 5 Twons in Sales" :
        st.write(Lowest_5_Twons_df)
    case "Top 5 Years in Sales" :
        st.write(Top_5_Years_df)
    case "Lowest 5 Years in Sales" :
        st.write(Lowest_5_Years_df)
    case "Top 5 Sales Ratio" :
        st.write(Top_5_Sales_Ratio_df)
    case "AVG Sales Amount" :
        st.write(AVG_Sale_Amount_df)
    case "AVG Sales Ratio" :
        st.write(AVG_Sales_Ratio_df)


# Charts


# Create a bar chart

fig, ax = plt.subplots()
ax.bar(df['Residential Type'], df['Assessed Value'])
ax.set_xlabel('Residential Type')
ax.set_ylabel('Assessed Value')
ax.set_title('Bar Chart - Residential Type vs Assessed Value')

# Display the chart in Streamlit

st.subheader("Interactive Bar Chart")
st.pyplot(fig)



# Another Bar Chart 

color_map = {
    'Nan': '#006400',
    'Single Family': 'darkblue',   # Dark navy
    'Condo': '#4B0082',           # Deep purple
    'Two Family': 'black',      # Dark magenta
    'Three Family': '#654321',    # Dark coral red
    'Four Family': '#014d4e'      # Dark amber
}





st.subheader("Bar Chart - Residential Type vs Assessed Value")
fig_1 = px.bar(df, x = 'Residential Type', y = 'Assessed Value',color='Residential Type',color_discrete_map=color_map)
st.plotly_chart(fig_1,use_container_width=True)



# Histogram
 
fig_2 = px.histogram(df, x = 'List Year', nbins = 20, title = 'Sale Amount Distribution by Year')
st.plotly_chart(fig_2,use_container_width=True)



# ScatterPlot

st.subheader("Bar Chart - Residential Type vs Assessed Value")
fig_3 = px.scatter(df, x = 'Residential Type', y = 'Assessed Value',color='Residential Type',color_discrete_map=color_map)
st.plotly_chart(fig_3,use_container_width=True)



# Pie

fig_4 = px.pie(df, names = 'Years until sold', title = 'Distribution of how many years real estates took until sold')
st.plotly_chart(fig_4,use_container_width=True)



# Line

df_grouped = df.groupby('Residential Type', as_index=False)['Sale Amount'].mean()

fig_5 = px.line(df_grouped,
                x='Residential Type',
                y='Sale Amount',
                title='Average Sale Amount by Residential Type')

st.plotly_chart(fig_5,use_container_width=True)



# line

Highest_5_Twons = df.groupby('Town',as_index=False)['Sale Amount'].sum().sort_values(by='Sale Amount', ascending = False).head(5)
fig_6 = px.line(Highest_5_Twons,
                x='Town',
                y='Sale Amount',
                title=' Highest 5 Twons by Sale Amount')

st.plotly_chart(fig_6,use_container_width=True)



# line

Lowest_5_Twons = df.groupby('Town',as_index=False)['Sale Amount'].min().sort_values(by='Sale Amount', ascending = False).head(5)
fig_6 = px.line(Lowest_5_Twons,
                x='Town',
                y='Sale Amount',
                title=' Lowest 5 Twons by Sale Amount')

st.plotly_chart(fig_6,use_container_width=True)



# Pie

fig_7 = px.pie(df, names = 'List Year', title = 'Distribution of List Year')
st.plotly_chart(fig_7,use_container_width=True)



# ScatterPlot

st.subheader("Bar Chart - Property Type vs Sale Amount")
fig_8 = px.scatter(df, x = 'Property Type', y = 'Sale Amount',color='Property Type',color_discrete_map=color_map)
st.plotly_chart(fig_8,use_container_width=True)


import pandas as pd

df=pd.read_csv("tiktok_dataset.csv")
print(df.head(10))
print(df.columns)
print(df.head())
print(df.tail(10))
print(df.shape) #rows&columns
df.info()
#df.isnull() maps every cell in your dataset to True if the value is missing,& False if it is not.
#.sum() aggregates those values column-by-column. 
#Python treats True as 1 and False as 0, effectively adding up all the missing values.print() outputs the results to your console.
print(df.describe())               #summary statistics
print(df.isnull().sum())  
print(df.isnull().sum().sum())
print(df.duplicated())              #check for duplicate rows in a DataFrame,True (it's a copy of a previous row) or False (it is unique).
print(df.duplicated().sum())
print(df.drop_duplicates())        #remove duplicate rows from a DataFrame
#drop() removes specific rows or columns by their explicit names or index labels. By default, it removes rows (axis=0). You can also specify axis=1 to remove columns.
#dropna()dropna automatically filters out rows or columns that contain missing or null values 
print(df.dropna())
df_sorted = df.sort_values(by=["video_view_count", "video_like_count"], ascending=[True, False])
print(df_sorted.head())
df["Total Engagement"]=df["video_like_count"]+df["video_share_count"]+df["video_comment_count"]
print(df)
df["Engagement Rate"] = (df["Total Engagement"] / df["video_view_count"]) * 100
print(df)
columns = ["video_view_count", "video_like_count", "video_comment_count", "video_share_count"]
print("Average")
print( df[columns].mean)
print( df[columns].max)
print( df[columns].min)
print( df[columns].median)
print( df[columns].std)
df.to_csv("cleaned.csv",index=False)


# Data Analysis Project

"""
# Execute Basic Commands (head, info, describe)
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

print(df.head())
print(df.info())
print(df.describe())





# Data Cleaning Techniques
# 1) Handling Missing Values
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

# Check for missing values
print("Missing values in each column:\n")
print(df.isnull().sum())


# 2) Renaming Columns   (Renaming Specific Columns)
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

df.rename(columns={
'order_id': 'Order ID',
'order_date': 'Order Date',
'brand': 'Brand',
'model_name': 'Model Name',
'category': 'Category',
'gender': 'Gender',
'size': 'Size',
'color': 'Color'
}, inplace=True)

print(df.columns)


# 3) Handling Duplicate Records
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

# Check duplicate records
print("Duplicate Records:", df.duplicated().sum())


# 4) Detecting Outliers
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

# Working on numerical columns
numeric_cols = df.select_dtypes(include=['int64', 'float64'])

for col in numeric_cols:
    Q1 = numeric_cols[col].quantile(0.25)
    Q3 = numeric_cols[col].quantile(0.75)
    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
    print(f"Outliers in {col}: {outliers.shape[0]}")





# Data Transformation Techniques
# 1) Scaling Data
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

# Numerical columns for scaling
num_cols = ('final_price_usd','revenue_usd')


# 2)
# (a) Normalization
# Apply Min-Max Scaling (Normalization)
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Apply Min-Max Normalization
scaler_minmax = MinMaxScaler()
df['Final_Price_USD_Normalized'] = scaler_minmax.fit_transform(df[['final_price_usd']])
df['Revenue_USD_Normalized'] = scaler_minmax.fit_transform(df[['revenue_usd']])
print("\n After Min-Max Normalization:")
print(df[['final_price_usd', 'Final_Price_USD_Normalized']].head())
print(df[['revenue_usd', 'Revenue_USD_Normalized']].head())
print("\n")


# (b) Standardization (Z-Score)
scaler_std = StandardScaler()

df['Final_Price_USD_Scaler'] = scaler_std.fit_transform(df[['final_price_usd']])
df['Revenue_USD_Scaler'] = scaler_std.fit_transform(df[['revenue_usd']])
print("\n After Standardization (Z-Score)")
print(df[['final_price_usd', 'Final_Price_USD_Scaler']].head())
print(df[['revenue_usd', 'Revenue_USD_Scaler']].head())


# 3) Binning
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

# Equal-width binning for 'revenue_usd'
bins = [0, 300, 500, df['revenue_usd'].max()]
labels = ['Low', 'Medium', 'High']
df['revenue_usd_bin'] = pd.cut(df['revenue_usd'], bins=bins, labels=labels, include_lowest=True)
print("\nEqual-width Binning on revenue_usd:")
print(df[['revenue_usd', 'revenue_usd_bin']].head(30))


# 4) Aggregations
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

result = df.groupby('brand').agg({
    'size': ['mean', 'min', 'max'],
    'base_price_usd': ['mean', 'sum']
})

print(result)


# 5) Data Type Conversion
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

# Display data types
print("Data Types Before Conversion:\n")
print(df.dtypes)
print("\n")

df['size'] = df['size'].astype(float)
df['revenue_usd'] = df['revenue_usd'].astype(int)
print(df['size'].dtypes)
print(df['revenue_usd'].dtypes)





# EDA:- Exploratory Data Analysis
# 1) Univariate Analysis (Non-Graphical)
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

print("Category Frequency:")
print(df['category'].value_counts())

print("\nGender Frequency:")
print(df['gender'].value_counts())

print("\nCountry Frequency:")
print(df['country'].value_counts())


# 2)
# (a) Bivariate (Graphical)
# Code:-
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

sns.scatterplot(x='base_price_usd', y='final_price_usd', data=df, color='magenta')

plt.title("Base Price vs Final Price Distribution")
plt.show()


# (b) Multivariate (Graphical)
# Code:-
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

plt.figure(figsize=(8, 6))
sns.heatmap(df[['base_price_usd','final_price_usd','size']].corr(), annot=True, cmap='coolwarm')

plt.show()





# Feature Engineering
# 1) One-Hot Encoding
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

# One-Hot Encoding for customer_income_level
income_encoded = pd.get_dummies(
    df['customer_income_level'],
    prefix='income',
    dtype=int
)

print("\nOne-Hot Encoding (customer_income_level):")
print(income_encoded)


# 2) Label Encoding
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

# Label Encoding (for ordinal or simplecategorical data)
from sklearn.preprocessing import LabelEncoder

le = LabelEncoder()

# Encode 'country' column
df['Country_Encoded'] = le.fit_transform(df['country'])

print("\nLabel Encoding")
print(df[['country', 'Country_Encoded']].head(18))


# 3) Dummy Variable Creation
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

# Create dummy variables (drop first category)
df_dummy = pd.get_dummies(
    df['customer_income_level'],
    prefix='income',
    drop_first=True,
    dtype=int
)

print("Dummy Variables:")
print(df_dummy.head())


# 4) Feature Extraction
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

# Convert to datetime
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')

# Feature extraction from date
df['order_year'] = df['order_date'].dt.year
df['order_month'] = df['order_date'].dt.month

print(df[['order_date', 'order_year', 'order_month']].head())


# 5) Feature Scaling
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

# Numerical columns for scaling
num_cols = ('final_price_usd','customer_rating')


# 2)
# (a) Normalization
# Apply Min-Max Scaling (Normalization)
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Apply Min-Max Normalization
scaler_minmax = MinMaxScaler()
df['Final_Price_USD_Normalized'] = scaler_minmax.fit_transform(df[['final_price_usd']])
df['Customer_Rating_Normalized'] = scaler_minmax.fit_transform(df[['customer_rating']])
print("\n After Min-Max Normalization:")
print(df[['final_price_usd', 'Final_Price_USD_Normalized']].head())
print(df[['customer_rating', 'Customer_Rating_Normalized']].head())
print("\n")


# (b) Standardization (Z-Score)
scaler_std = StandardScaler()

df['Final_Price_USD_Scaler'] = scaler_std.fit_transform(df[['final_price_usd']])
df['Customer_Rating_Scaler'] = scaler_std.fit_transform(df[['customer_rating']])
print("\n After Standardization (Z-Score)")
print(df[['final_price_usd', 'Final_Price_USD_Scaler']].head())
print(df[['customer_rating', 'Customer_Rating_Scaler']].head())


# 6) Dimensionality Reduction
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

from sklearn.decomposition import PCA

# Select numerical features
features = df[['base_price_usd', 'revenue_usd']]

# Apply PCA
pca = PCA(n_components=1)
df['pca_feature'] = pca.fit_transform(features)

print("PCA Output:")
print(df[['pca_feature']].head())





# Text Data Processing Techniques
# 1) Convert Text to Uppercase (Standardization)
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

df['category'] = df['category'].str.upper()
df['gender'] = df['gender'].str.upper()
df['payment_method'] = df['payment_method'].str.upper()

print("\nText Data Standardization (Uppercase):")
print(df[['category', 'gender', 'payment_method']].head(10))


# 2) Tokenization
# Code:-
import pandas as pd

# Read CSV File
df = pd.read_csv("C:\\Users\\Bandhan Hingmire\\OneDrive\\Desktop\\Data Science\\sports_sales.csv")

# Tokenization of text columns
df['category_tokens'] = df['category'].astype(str).str.split()
df['payment_method_tokens'] = df['payment_method'].astype(str).str.split()

# Output only tokenized columns
print("\nTokenization Output:")
print(df[['category_tokens', 'payment_method_tokens']].head(10))
"""





import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def run_analysis():
    print("starting data analysis...")
    
    # 1. load the data
    df = pd.read_csv("messy_dataset.csv")
    
    # 2. data cleaning
    # remove exact duplicate rows
    df = df.drop_duplicates()
    
    # fix columns that have text mixed with numbers
    df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
    df['Profit'] = pd.to_numeric(df['Profit'], errors='coerce')
    
    # drop any rows that still have missing or broken data
    df = df.dropna()
    print("data cleaning complete.")
    
    # 3. data manipulation
    # using a lambda function (as requested in the assignment) to find profit margin
    df['Profit_Margin'] = df.apply(lambda row: row['Profit'] / row['Sales'] if row['Sales'] > 0 else 0, axis=1)
    
    # print summary statistics
    print("\n--- summary stats ---")
    print(df[['Sales', 'Profit', 'Age']].describe())
    
    # 4. visualisations (using absolute default styles)
    
    # first chart: bar chart
    sns.barplot(x='Category', y='Sales', data=df)
    plt.title('Sales by Category')
    plt.show()

    # second chart: scatter plot
    sns.scatterplot(x='Sales', y='Profit', data=df)
    plt.title('Sales vs Profit')
    plt.show()
    
    # third chart: histogram
    sns.histplot(df['Age'])
    plt.title('Age Distribution')
    plt.show()
    
    # 5. interactive dashboard (for the highest grade bracket)
    print("\n--- interactive filter ---")
    chosen_category = input("enter a category to filter (e.g. Electronics, Clothing): ")
    
    # filter the dataset based on what the user typed
    filtered_df = df[df['Category'] == chosen_category]
    
    if not filtered_df.empty:
        # show a special chart just for that category
        sns.barplot(x='Gender', y='Sales', data=filtered_df)
        plt.title("Sales by Gender for " + chosen_category)
        plt.show()
    else:
        print("category not found. please try again.")

if __name__ == "__main__":
    run_analysis()
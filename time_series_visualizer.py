import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv('fcc-forum-pageviews.csv', index_col="date", parse_dates=True)

# Clean data
# Filter out days in the top 2.5% or bottom 2.5%
df = df[(df['value'] >= df['value'].quantile(0.025)) 
        & (df['value'] <= df['value'].quantile(0.975))]

def draw_line_plot():
    # Draw line plot
    fig = plt.figure(figsize=(12,6))
    plt.plot(df.index, df.value)
    plt.xlabel('Date')
    plt.ylabel('Page Views')
    
    # Use cross-platform month formatting (remove leading zeros)
    start_date = df.index[0]
    end_date = df.index[-1]
    title = f"Daily freeCodeCamp Forum Page Views {start_date.month}/{start_date.year}-{end_date.month}/{end_date.year}"
    plt.title(title)

    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    df_bar = df.copy()
    df_bar['year'] = df.index.year
    df_bar['month'] = df.index.month
    df_bar['month_name'] = df.index.strftime('%B')

    # Group by year and month, calculate mean
    df_bar = df_bar.groupby(['year', 'month'])['value'].mean().reset_index()
    df_bar = df_bar.pivot(index='year', columns='month', values='value')
    df_bar.columns = ['January', 'February', 'March', 'April', 'May', 'June', 
                     'July', 'August', 'September', 'October', 'November', 'December']
    
    # Fill NaN values with 0 for months with no data
    df_bar = df_bar.fillna(0)

    # Draw bar plot using pandas plot (which matches the test expectations)
    fig = df_bar.plot(kind='bar', figsize=(12, 6)).figure
    plt.xlabel('Years')
    plt.ylabel('Average Page Views')
    plt.legend(title='Months')
    
    # Adjust layout to prevent legend overlap
    plt.tight_layout()

    # Save image and return fig
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    months = pd.date_range('2020-01', '2020-12', freq='MS') \
            .strftime('%b').tolist()

    # Draw box plots (using Seaborn)
    fig, axes = plt.subplots(1,2, figsize=(16,4))

    ax = axes[0]
    sns.boxplot(x="year", y="value", data=df_box, ax=ax)
    ax.set_title('Year-wise Box Plot (Trend)')
    ax.set_xlabel('Year')
    ax.set_ylabel('Page Views')

    ax = axes[1]
    sns.boxplot(x="month", y="value", data=df_box, order=months, ax=ax)
    ax.set_title('Month-wise Box Plot (Seasonality)')
    ax.set_xlabel('Month')
    ax.set_ylabel('Page Views')

    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig
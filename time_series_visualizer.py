import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv('fcc-forum-pageviews.csv',
                parse_dates=['date'],
                index_col='date')

# Clean data
df = df[
    (df['value'] >=df['value'].quantile(0.025))&
    (df['value']<=df['value'].quantile(0.975))
]


def draw_line_plot():
    # Draw line plot
    plt.close('all')
    df_line = df.copy()

    fig, ax=plt.subplots(figsize=(15,5))    
    ax.plot(df_line.index, df_line['value'], color='red')
    ax.set_title('Daily freeCodeCamp forum page  views')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page view')




    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    plt.close('all')
    df_bar = df.copy()
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month_name()
    months = [
    'January', 'February', 'March', 'April',
    'May', 'June', 'July', 'August',
    'September', 'October', 'November', 'December'
]
    df_bar['month'] = pd.Categorical(
        df_bar['month'],
        categories=months,
        ordered=True
    )
    df_bar = df_bar.groupby(['year', 'month'])['value'].mean()
    df_bar = df_bar.unstack()

    fig,ax = plt.subplots(figsize=(10,8))
    df_bar.plot(kind='bar',ax=ax)
    
    ax.set_xlabel('Years')
    ax.set_ylabel('Average page view')
    ax.legend(title='Months')

    # Draw bar plot





    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]
    months = [
        'Jan', 'Feb', 'Mar', 'Apr',
        'May', 'Jun', 'Jul', 'Aug',
        'Sep', 'Oct', 'Nov', 'Dec'
    ]
    df_box['month'] = pd.Categorical(
    df_box['month'],
    categories=months,
    ordered=True
    )
    fig, axes = plt.subplots(1, 2, figsize=(20, 8))
    sns.boxplot(
    x='year',
    y='value',
    data=df_box,
    ax=axes[0]
    )
    axes[0].set_title('Year wise box plot')
    axes[0].set_xlabel('year')
    axes[0].set_ylabel('page view')

    sns.boxplot(
    x='month',
    y='value',
    data=df_box,
    ax=axes[1]
    )
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    # Draw box plots (using Seaborn)





    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig

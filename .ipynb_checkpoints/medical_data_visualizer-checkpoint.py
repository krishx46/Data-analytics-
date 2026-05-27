import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv('medical_examination.csv')

# 2
df['overweight'] = (df['weight']/((df['height'] / 100) ** 2) > 25).astype(int)
df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
df['gluc'] = (df['gluc']>1).astype(int)
# 3


# 4
def draw_cat_plot():
    # 5
    df_melted = pd.melt(
    df,
    id_vars = 'cardio',
    value_vars= ['cholesterol',	'gluc',	'smoke','alco', 'active', 'overweight'],
    value_name = 'value',
)



    # 6
    df_cat = df_melted.groupby(['cardio', 'variable', 'value']).size().reset_index(name='total')
    

    # 7
    



    # 8
    fig = sns.catplot(
    data = df_cat,
    x='variable',
    y='total',
    hue='value',
    col='cardio',
    kind='bar'
)    


    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    # 11
    df_heat =  df[
    (df['ap_lo'] <= df['ap_hi']) &
    (df['height']>=df['height'].quantile(0.025))&
    (df['height']<=df['height'].quantile(0.975))&
    (df['weight']>=df['weight'].quantile(0.025))&
    (df['weight']<=df['weight'].quantile(0.975))
    ]

    # 12
    corr =df_heat.corr()

    # 13
    mask = np.triu(np.ones_like(corr))



    # 14
    fig, ax = plt.subplots(figsize=(12,10))
    sns.heatmap(
    corr,
    mask=mask,
    annot =True,
    fmt='.1f',
    square = 'True',
    ax=ax
)

    # 15



    # 16
    fig.savefig('heatmap.png')
    return fig

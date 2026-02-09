import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as mtick
import os

if not os.path.exists('results'):
    os.makedirs('results')

def generate_visualizations():
    sns.set_theme(style="whitegrid", context="talk")
    
    try:
        df = pd.read_csv('results/aov_analysis.csv').round(2)
        fig, ax1 = plt.subplots(figsize=(14, 7))
        ax2 = ax1.twinx()
        
        sns.lineplot(data=df, x='month', y='total_revenue', ax=ax1, color='#2c7bb6', marker='o', linewidth=3, label='Total Revenue')
        sns.lineplot(data=df, x='month', y='aov', ax=ax2, color='#d7191c', marker='s', linewidth=2, linestyle='--', label='AOV')
        
        ax1.set_title('Marketplace Revenue vs. Average Order Value (AOV)', fontsize=18, pad=20)
        ax1.set_xlabel('Month', fontweight='bold')
        ax1.set_ylabel('Total Revenue', fontweight='bold', color='#2c7bb6')
        ax2.set_ylabel('AOV ($)', fontweight='bold', color='#d7191c')
        
        ax1.yaxis.set_major_formatter(mtick.StrMethodFormatter('${x:,.0f}'))
        ax2.yaxis.set_major_formatter(mtick.StrMethodFormatter('${x:,.0f}'))
        
        ax1.tick_params(axis='x', rotation=45)
        fig.legend(loc='upper left', bbox_to_anchor=(0.1, 0.85), frameon=True)
        
        plt.tight_layout()
        plt.savefig('results/viz_revenue_aov.png', dpi=120)
        print("Generated: viz_revenue_aov.png")
    except Exception as e: print(f"Error Revenue/AOV: {e}")

    try:
        df = pd.read_csv('results/logistics_otdr.csv')
        df = df.sort_values('on_time_delivery_rate_pct', ascending=False)
        
        plt.figure(figsize=(12, 10))
        colors = ['#1a9641' if x >= 90 else '#d7191c' for x in df['on_time_delivery_rate_pct']]
        
        sns.barplot(data=df, x='on_time_delivery_rate_pct', y='customer_state', palette=colors)
        plt.axvline(90, color='black', linestyle='--', linewidth=2, label='90% Target')
        
        plt.title('On-Time Delivery Rate (OTDR) by State', fontsize=18)
        plt.xlabel('Success Rate (%)', fontweight='bold')
        plt.ylabel('State', fontweight='bold')
        plt.legend(loc='lower left')
        
        plt.tight_layout()
        plt.savefig('results/viz_logistics_performance.png', dpi=120)
        print("Generated: viz_logistics_performance.png")
    except Exception as e: print(f"Error Logistics: {e}")

    try:
        df = pd.read_csv('results/delay_vs_review.csv').round(2)
        plt.figure(figsize=(10, 6))
        
        sns.barplot(data=df, x='review_score', y='avg_delay', palette='RdYlGn')
        plt.axhline(-10, color='red', linestyle=':', label='Critical Buffer (-10 Days)')
        
        plt.title('Impact of Shipping Buffer on Review Scores', fontsize=18)
        plt.xlabel('Review Rating (Stars)', fontweight='bold')
        plt.ylabel('Avg Days Early (Negative = Before Estimate)', fontweight='bold')
        plt.legend()
        
        plt.tight_layout()
        plt.savefig('results/viz_delay_vs_review.png', dpi=120)
        print("Generated: viz_delay_vs_review.png")
    except Exception as e: print(f"Error Review Score: {e}")

    try:
        df = pd.read_csv('results/category_retention.csv').head(10)
        plt.figure(figsize=(12, 7))
        
        ax = sns.barplot(data=df, x='cat_retention_rate', y='category', palette='viridis')
        plt.title('Top 10 High-Retention Product Categories', fontsize=18)
        plt.xlabel('Repeat Purchase Rate (%)', fontweight='bold')
        plt.ylabel('', fontweight='bold')
        
        ax.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
        
        plt.tight_layout()
        plt.savefig('results/viz_category_retention.png', dpi=120)
        print("Generated: viz_category_retention.png")
    except Exception as e: print(f"Error Retention: {e}")

    try:
        df = pd.read_csv('results/mom_growth.csv').round(2).fillna(0)
        plt.figure(figsize=(14, 7))
        
        ax = sns.barplot(data=df, x='month', y='mom_growth_pct', 
                         palette=['#d7191c' if x < 0 else '#1a9641' for x in df['mom_growth_pct']])
        
        plt.yscale('symlog') 
        plt.axhline(0, color='black', linewidth=1)
        
        plt.title('MoM Revenue Growth % (Log Scale for Outliers)', fontsize=18)
        plt.ylabel('Growth Rate (%)', fontweight='bold')
        plt.xlabel('Month', fontweight='bold')
        plt.xticks(rotation=45)
        
        for i, val in enumerate(df['mom_growth_pct']):
            if "2018" in str(df['month'].iloc[i]):
                plt.text(i, val, f'{val}%', ha='center', va='bottom' if val >= 0 else 'top', fontsize=10)

        plt.tight_layout()
        plt.savefig('results/viz_mom_growth.png', dpi=120)
        print("Generated: viz_mom_growth.png")
    except Exception as e: print(f"Error MoM Growth: {e}")

if __name__ == "__main__":
    generate_visualizations()
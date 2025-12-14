import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

DB_PATH = './Database/data.db'

def get_db_connection():
    # Create and return a database connection
    return sqlite3.connect(DB_PATH)

def plot_members_per_branch():
    # Chart 1: Bar Chart - Number of Members per Branch
    conn = get_db_connection()

    query = """
    SELECT BranchName, COUNT(MemberID) as MemberCount
    FROM MemberRegistrations
    GROUP BY BranchName
    ORDER BY MemberCount DESC
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()

    plt.figure(figsize=(10, 6))
    plt.bar(df['BranchName'], df['MemberCount'], color='skyblue')
    plt.title('Number of Members per Branch')
    plt.xlabel('Branch Name')
    plt.ylabel('Count')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    
def plot_age_distribution():
    # Chart 2: Histogram - Member Age Distribution

    conn = get_db_connection()

    query = "SELECT Age FROM Members WHERE Age IS NOT NULL"
    
    df = pd.read_sql_query(query, conn)
    conn.close()

    plt.figure(figsize=(10, 6))
    plt.hist(df['Age'], bins=15, color='lightgreen', edgecolor='black')
    plt.title('Distribution of Member Ages')
    plt.xlabel('Age')
    plt.ylabel('Frequency')
    plt.grid(axis='y', alpha=0.75)
    plt.show()

def plot_age_vs_visits():
    # Chart 3: Scatter Plot - Member Age vs. Monthly Visits

    conn = get_db_connection()
    
    query = """
    SELECT 
        m.Age, 
        mr.MonthlyVisits
    FROM Members m
    JOIN MemberRegistrations mr ON m.GlobalMemberID = mr.GlobalMemberID
    WHERE m.Age IS NOT NULL 
      AND mr.MonthlyVisits IS NOT NULL
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()

    plt.figure(figsize=(10, 6)) 
    
    plt.scatter(
        df['Age'], 
        df['MonthlyVisits'], 
        color='purple',
        alpha=0.6, 
        edgecolors='w', 
        s=60
    )

    plt.title('Member Age vs. Monthly Visits')
    plt.xlabel('Age')
    plt.ylabel('Monthly Visits')
    plt.grid(True, alpha=0.5)
    plt.tight_layout()
    plt.show()


def plot_goal_vs_membership_stacked():
    # Chart 4: Stacked Bar Chart - Fitness Goal vs. Membership Type
    
    conn = get_db_connection()

    query = """
    SELECT FitnessGoal, MembershipType, COUNT(*) as Count 
    FROM MemberRegistrations 
    WHERE FitnessGoal IS NOT NULL AND MembershipType IS NOT NULL
    GROUP BY FitnessGoal, MembershipType
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()

    pivot_df = df.pivot(index='FitnessGoal', columns='MembershipType', values='Count').fillna(0)

    ax = pivot_df.plot(kind='bar', stacked=True, figsize=(12, 7), colormap='viridis')
    
    plt.title('Fitness Goal vs. Membership Type Distribution')
    plt.xlabel('Fitness Goal')
    plt.ylabel('Number of Members')
    plt.xticks(rotation=45)
    plt.legend(title='Membership Type')
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":

    # 设置绘图风格
    plt.style.use('seaborn-v0_8')

    plot_members_per_branch()
    plot_age_distribution()
    plot_age_vs_visits()
    plot_goal_vs_membership_stacked()
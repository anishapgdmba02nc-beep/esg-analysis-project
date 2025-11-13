"""
GREENLENS ESG ANALYSIS - SINGLE PAGE APPLICATION
Complete ESG analysis with data loading, processing, scoring and visualization
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings

warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

print("🚀 GreenLens ESG Analysis Platform Started...")


# =============================================================================
# 1. SAMPLE DATA CREATION - Realistic ESG Data
# =============================================================================

def create_sample_esg_data():
    """Create realistic sample ESG data for demonstration"""
    np.random.seed(42)

    companies = [
        'TechCorp Global', 'GreenEnergy Solutions', 'EcoManufacturing Inc',
        'Sustainable Finance Co', 'CleanWater Ltd', 'SolarPower Systems',
        'WindEnergy Corp', 'OrganicFoods Co', 'RecycleTech Ltd', 'EcoTransport Inc',
        'GreenBuild Materials', 'CarbonCapture Tech', 'BioEnergy Solutions',
        'Sustainable Fashion Co', 'EcoTourism Ltd'
    ]

    sectors = ['Technology', 'Energy', 'Manufacturing', 'Finance', 'Utilities',
               'Energy', 'Energy', 'Consumer Goods', 'Technology', 'Transportation',
               'Construction', 'Technology', 'Energy', 'Consumer Goods', 'Services']

    # Create realistic ESG metrics
    data = {
        'company_name': companies,
        'sector': sectors,
        'market_cap_billions': np.random.uniform(5, 150, 15),

        # Environmental Metrics
        'carbon_emissions_scope1': np.random.uniform(1000, 50000, 15),
        'carbon_emissions_scope2': np.random.uniform(500, 25000, 15),
        'energy_consumption_gwh': np.random.uniform(100, 5000, 15),
        'renewable_energy_pct': np.random.uniform(10, 95, 15),
        'water_usage_ml': np.random.uniform(100, 5000, 15),
        'waste_reduction_pct': np.random.uniform(20, 90, 15),
        'recycling_rate': np.random.uniform(30, 95, 15),

        # Social Metrics
        'employee_satisfaction': np.random.uniform(3.0, 4.8, 15),
        'gender_diversity_pct': np.random.uniform(25, 55, 15),
        'employee_turnover_pct': np.random.uniform(5, 25, 15),
        'training_hours_employee': np.random.uniform(10, 50, 15),
        'work_safety_index': np.random.uniform(80, 98, 15),
        'community_investment_millions': np.random.uniform(1, 20, 15),

        # Governance Metrics
        'board_diversity_pct': np.random.uniform(20, 50, 15),
        'executive_pay_ratio': np.random.uniform(50, 200, 15),
        'independent_directors_pct': np.random.uniform(40, 80, 15),
        'ethics_compliance_score': np.random.uniform(70, 98, 15),
        'shareholder_rights_score': np.random.uniform(60, 95, 15),
        'transparency_index': np.random.uniform(65, 95, 15)
    }

    df = pd.DataFrame(data)

    # Add some correlation to make data more realistic
    df['renewable_energy_pct'] = df['renewable_energy_pct'] * (1 + df['ethics_compliance_score'] / 100)
    df['employee_satisfaction'] = df['employee_satisfaction'] * (1 + df['training_hours_employee'] / 100)

    return df


# =============================================================================
# 2. DATA PREPROCESSING AND CLEANING
# =============================================================================

def preprocess_esg_data(df):
    """Clean and preprocess ESG data"""
    print("🔄 Preprocessing ESG data...")

    # Create a copy
    processed_df = df.copy()

    # Handle any missing values
    numeric_cols = processed_df.select_dtypes(include=[np.number]).columns
    processed_df[numeric_cols] = processed_df[numeric_cols].fillna(processed_df[numeric_cols].median())

    # Create additional useful metrics
    processed_df['total_carbon_emissions'] = (
            processed_df['carbon_emissions_scope1'] + processed_df['carbon_emissions_scope2']
    )

    processed_df['carbon_intensity'] = (
            processed_df['total_carbon_emissions'] / processed_df['market_cap_billions']
    )

    print(f"✅ Data preprocessing completed. Shape: {processed_df.shape}")
    return processed_df


# =============================================================================
# 3. ESG SCORING CALCULATION
# =============================================================================

def calculate_esg_scores(df):
    """Calculate comprehensive ESG scores"""
    print("📊 Calculating ESG scores...")

    scored_df = df.copy()

    # Normalize metrics (0-100 scale)
    def normalize_series(series, reverse=False):
        """Normalize a series to 0-100 scale"""
        if reverse:
            return 100 * (series.max() - series) / (series.max() - series.min())
        else:
            return 100 * (series - series.min()) / (series.max() - series.min())

    # ENVIRONMENTAL SCORE (40% weight)
    environmental_metrics = {
        'carbon_intensity': 0.25,  # Lower is better (reverse)
        'renewable_energy_pct': 0.25,
        'waste_reduction_pct': 0.20,
        'recycling_rate': 0.20,
        'water_usage_ml': 0.10  # Lower is better (reverse)
    }

    env_score = 0
    for metric, weight in environmental_metrics.items():
        if metric in ['carbon_intensity', 'water_usage_ml']:
            normalized = normalize_series(scored_df[metric], reverse=True)
        else:
            normalized = normalize_series(scored_df[metric])
        env_score += normalized * weight

    scored_df['environmental_score'] = env_score

    # SOCIAL SCORE (30% weight)
    social_metrics = {
        'employee_satisfaction': 0.25,
        'gender_diversity_pct': 0.20,
        'training_hours_employee': 0.15,
        'work_safety_index': 0.20,
        'community_investment_millions': 0.10,
        'employee_turnover_pct': 0.10  # Lower is better (reverse)
    }

    social_score = 0
    for metric, weight in social_metrics.items():
        if metric == 'employee_turnover_pct':
            normalized = normalize_series(scored_df[metric], reverse=True)
        else:
            normalized = normalize_series(scored_df[metric])
        social_score += normalized * weight

    scored_df['social_score'] = social_score

    # GOVERNANCE SCORE (30% weight)
    governance_metrics = {
        'board_diversity_pct': 0.25,
        'independent_directors_pct': 0.25,
        'ethics_compliance_score': 0.20,
        'shareholder_rights_score': 0.15,
        'transparency_index': 0.15
    }

    governance_score = 0
    for metric, weight in governance_metrics.items():
        normalized = normalize_series(scored_df[metric])
        governance_score += normalized * weight

    scored_df['governance_score'] = governance_score

    # OVERALL ESG SCORE
    scored_df['overall_esg_score'] = (
            scored_df['environmental_score'] * 0.4 +
            scored_df['social_score'] * 0.3 +
            scored_df['governance_score'] * 0.3
    )

    # Add rating categories
    def get_esg_rating(score):
        if score >= 80:
            return 'AAA'
        elif score >= 70:
            return 'AA'
        elif score >= 60:
            return 'A'
        elif score >= 50:
            return 'BBB'
        elif score >= 40:
            return 'BB'
        elif score >= 30:
            return 'B'
        else:
            return 'CCC'

    scored_df['esg_rating'] = scored_df['overall_esg_score'].apply(get_esg_rating)

    print("✅ ESG scoring completed!")
    return scored_df


# =============================================================================
# 4. BENCHMARKING ANALYSIS
# =============================================================================

def perform_benchmarking_analysis(df):
    """Perform sector benchmarking and comparative analysis"""
    print("📈 Performing benchmarking analysis...")

    # Sector-wise averages
    sector_benchmarks = df.groupby('sector').agg({
        'overall_esg_score': ['mean', 'std', 'min', 'max'],
        'environmental_score': 'mean',
        'social_score': 'mean',
        'governance_score': 'mean'
    }).round(2)

    sector_benchmarks.columns = ['_'.join(col).strip() for col in sector_benchmarks.columns.values]
    sector_benchmarks = sector_benchmarks.reset_index()

    # Identify leaders and laggards
    df['sector_rank'] = df.groupby('sector')['overall_esg_score'].rank(ascending=False, method='dense')
    df['overall_rank'] = df['overall_esg_score'].rank(ascending=False, method='dense')

    # Performance categorization
    def get_performance_category(row):
        sector_avg = df[df['sector'] == row['sector']]['overall_esg_score'].mean()
        if row['overall_esg_score'] >= sector_avg + 10:
            return 'Leader'
        elif row['overall_esg_score'] <= sector_avg - 10:
            return 'Laggard'
        else:
            return 'Average'

    df['performance_category'] = df.apply(get_performance_category, axis=1)

    return df, sector_benchmarks


# =============================================================================
# 5. VISUALIZATION FUNCTIONS
# =============================================================================

def create_esg_dashboard_visualizations(df):
    """Create comprehensive ESG visualizations"""
    print("📊 Creating visualizations...")

    # 5.1 Overall ESG Score Distribution
    plt.figure(figsize=(15, 12))

    plt.subplot(2, 3, 1)
    plt.hist(df['overall_esg_score'], bins=15, alpha=0.7, color='lightgreen', edgecolor='black')
    plt.axvline(df['overall_esg_score'].mean(), color='red', linestyle='--',
                label=f'Mean: {df["overall_esg_score"].mean():.1f}')
    plt.xlabel('Overall ESG Score')
    plt.ylabel('Frequency')
    plt.title('Distribution of Overall ESG Scores')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # 5.2 ESG Scores by Sector
    plt.subplot(2, 3, 2)
    sector_scores = df.groupby('sector')['overall_esg_score'].mean().sort_values(ascending=False)
    sector_scores.plot(kind='bar', color='skyblue')
    plt.title('Average ESG Score by Sector')
    plt.xlabel('Sector')
    plt.ylabel('Average ESG Score')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)

    # 5.3 ESG Pillar Comparison
    plt.subplot(2, 3, 3)
    pillar_means = [df['environmental_score'].mean(), df['social_score'].mean(), df['governance_score'].mean()]
    pillars = ['Environmental', 'Social', 'Governance']
    plt.bar(pillars, pillar_means, color=['green', 'blue', 'purple'], alpha=0.7)
    plt.title('Average Scores by ESG Pillar')
    plt.ylabel('Average Score')
    plt.grid(True, alpha=0.3)

    # 5.4 Top 10 Companies by ESG Score
    plt.subplot(2, 3, 4)
    top_companies = df.nlargest(10, 'overall_esg_score')[['company_name', 'overall_esg_score']]
    plt.barh(range(len(top_companies)), top_companies['overall_esg_score'], color='lightcoral')
    plt.yticks(range(len(top_companies)), top_companies['company_name'])
    plt.xlabel('ESG Score')
    plt.title('Top 10 Companies by ESG Score')
    plt.gca().invert_yaxis()
    plt.grid(True, alpha=0.3)

    # 5.5 ESG Rating Distribution
    plt.subplot(2, 3, 5)
    rating_counts = df['esg_rating'].value_counts()
    plt.pie(rating_counts.values, labels=rating_counts.index, autopct='%1.1f%%', startangle=90)
    plt.title('ESG Rating Distribution')

    # 5.6 Correlation Heatmap
    plt.subplot(2, 3, 6)
    corr_columns = ['overall_esg_score', 'environmental_score', 'social_score', 'governance_score',
                    'market_cap_billions', 'carbon_intensity', 'employee_satisfaction']
    correlation_matrix = df[corr_columns].corr()
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, square=True)
    plt.title('ESG Metrics Correlation Heatmap')

    plt.tight_layout()
    plt.show()

    # 5.7 Interactive Plotly Visualizations
    print("Creating interactive visualizations...")

    # Interactive Scatter Plot
    fig1 = px.scatter(df, x='market_cap_billions', y='overall_esg_score',
                      size='market_cap_billions', color='sector',
                      hover_name='company_name', hover_data=['esg_rating'],
                      title='Market Cap vs ESG Score by Sector',
                      labels={'market_cap_billions': 'Market Cap (Billions $)',
                              'overall_esg_score': 'Overall ESG Score'})
    fig1.show()

    # Radar Chart for Top Companies
    top_5_companies = df.nlargest(5, 'overall_esg_score')
    fig2 = go.Figure()

    for _, company in top_5_companies.iterrows():
        fig2.add_trace(go.Scatterpolar(
            r=[company['environmental_score'], company['social_score'],
               company['governance_score'], company['environmental_score']],
            theta=['Environmental', 'Social', 'Governance', 'Environmental'],
            fill='toself',
            name=company['company_name']
        ))

    fig2.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
        title="ESG Pillar Comparison - Top 5 Companies"
    )
    fig2.show()


# =============================================================================
# 6. REPORT GENERATION
# =============================================================================

def generate_esg_report(df):
    """Generate comprehensive ESG analysis report"""
    print("\n" + "=" * 80)
    print("📑 GREENLENS ESG ANALYSIS REPORT")
    print("=" * 80)

    # Executive Summary
    print(f"\n📊 EXECUTIVE SUMMARY")
    print(f"• Total Companies Analyzed: {len(df)}")
    print(f"• Sectors Covered: {df['sector'].nunique()}")
    print(f"• Average ESG Score: {df['overall_esg_score'].mean():.1f}")
    print(f"• Score Range: {df['overall_esg_score'].min():.1f} - {df['overall_esg_score'].max():.1f}")

    # Top Performers
    print(f"\n🏆 TOP 5 ESG PERFORMERS")
    top_5 = df.nlargest(5, 'overall_esg_score')[['company_name', 'sector', 'overall_esg_score', 'esg_rating']]
    for _, row in top_5.iterrows():
        print(f"  • {row['company_name']} ({row['sector']}): {row['overall_esg_score']:.1f} - {row['esg_rating']}")

    # Sector Performance
    print(f"\n📈 SECTOR PERFORMANCE ANALYSIS")
    for sector in df['sector'].unique():
        sector_data = df[df['sector'] == sector]
        print(f"  • {sector}: Avg Score = {sector_data['overall_esg_score'].mean():.1f}, "
              f"Companies = {len(sector_data)}, "
              f"Best = {sector_data['overall_esg_score'].max():.1f}")

    # Performance Categories
    print(f"\n🎯 PERFORMANCE CATEGORIZATION")
    performance_summary = df['performance_category'].value_counts()
    for category, count in performance_summary.items():
        print(f"  • {category}: {count} companies")

    # Key Insights
    print(f"\n💡 KEY INSIGHTS")
    highest_env = df.nlargest(1, 'environmental_score').iloc[0]
    highest_social = df.nlargest(1, 'social_score').iloc[0]
    highest_gov = df.nlargest(1, 'governance_score').iloc[0]

    print(f"  • Environmental Leader: {highest_env['company_name']} ({highest_env['environmental_score']:.1f})")
    print(f"  • Social Leader: {highest_social['company_name']} ({highest_social['social_score']:.1f})")
    print(f"  • Governance Leader: {highest_gov['company_name']} ({highest_gov['governance_score']:.1f})")

    # Recommendations
    print(f"\n🎯 RECOMMENDATIONS")
    laggards = df[df['performance_category'] == 'Laggard']
    if not laggards.empty:
        print(f"  • Focus Improvement Areas for:")
        for _, company in laggards.iterrows():
            weakest_pillar = min(['Environmental', 'Social', 'Governance'],
                                 key=lambda x: company[x.lower() + '_score'])
            print(f"    - {company['company_name']} (Weakest: {weakest_pillar})")


# =============================================================================
# 7. MAIN EXECUTION FUNCTION
# =============================================================================

def main():
    """Main execution function"""
    print("🚀 Starting GreenLens ESG Analysis...")

    # Step 1: Create Sample Data
    print("\n1️⃣ CREATING SAMPLE ESG DATA...")
    esg_data = create_sample_esg_data()
    print(f"✅ Created sample data with {len(esg_data)} companies and {len(esg_data.columns)} metrics")

    # Step 2: Preprocess Data
    print("\n2️⃣ PREPROCESSING DATA...")
    processed_data = preprocess_esg_data(esg_data)

    # Step 3: Calculate ESG Scores
    print("\n3️⃣ CALCULATING ESG SCORES...")
    scored_data = calculate_esg_scores(processed_data)

    # Step 4: Benchmarking Analysis
    print("\n4️⃣ PERFORMING BENCHMARKING ANALYSIS...")
    benchmarked_data, sector_benchmarks = perform_benchmarking_analysis(scored_data)

    # Step 5: Generate Report
    print("\n5️⃣ GENERATING COMPREHENSIVE REPORT...")
    generate_esg_report(benchmarked_data)

    # Step 6: Create Visualizations
    print("\n6️⃣ CREATING VISUALIZATIONS...")
    create_esg_dashboard_visualizations(benchmarked_data)

    # Step 7: Save Results
    print("\n7️⃣ SAVING RESULTS...")
    benchmarked_data.to_csv('greenlens_esg_analysis_results.csv', index=False)
    sector_benchmarks.to_csv('sector_benchmarks.csv', index=False)

    print("\n🎉 GREENLENS ESG ANALYSIS COMPLETED SUCCESSFULLY!")
    print("📁 Output Files:")
    print("   • greenlens_esg_analysis_results.csv - Detailed company analysis")
    print("   • sector_benchmarks.csv - Sector-wise benchmarks")
    print("\n📊 Next Steps:")
    print("   • Review the generated visualizations")
    print("   • Analyze the ESG report for insights")
    print("   • Use results for investment decisions or sustainability reporting")


# =============================================================================
# 8. RUN THE APPLICATION
# =============================================================================

if __name__ == "__main__":
    main()
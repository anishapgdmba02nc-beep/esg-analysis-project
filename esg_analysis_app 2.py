"""
GREENLENS ESG ANALYSIS APPLICATION
Complete executable app with GUI, data processing, and export capabilities
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import os
import sys
import warnings
from datetime import datetime

# Suppress warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

print("🚀 GreenLens ESG Analysis Application Starting...")


class ESGAnalysisApp:
    """Main ESG Analysis Application Class"""

    def __init__(self):
        self.output_dir = "esg_analysis_results"
        self.data = None
        self.processed_data = None
        os.makedirs(self.output_dir, exist_ok=True)

    def create_sample_data(self):
        """Create realistic sample ESG data"""
        print("📊 Creating sample ESG data...")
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

        # Add correlations for realism
        df['renewable_energy_pct'] = df['renewable_energy_pct'] * (1 + df['ethics_compliance_score'] / 100)
        df['employee_satisfaction'] = df['employee_satisfaction'] * (1 + df['training_hours_employee'] / 100)

        self.data = df
        print(f"✅ Created data with {len(df)} companies and {len(df.columns)} metrics")
        return df

    def preprocess_data(self, df):
        """Clean and preprocess ESG data"""
        print("🔄 Preprocessing data...")
        processed_df = df.copy()

        # Handle missing values
        numeric_cols = processed_df.select_dtypes(include=[np.number]).columns
        processed_df[numeric_cols] = processed_df[numeric_cols].fillna(processed_df[numeric_cols].median())

        # Create additional metrics
        processed_df['total_carbon_emissions'] = (
                processed_df['carbon_emissions_scope1'] + processed_df['carbon_emissions_scope2']
        )

        processed_df['carbon_intensity'] = (
                processed_df['total_carbon_emissions'] / processed_df['market_cap_billions']
        )

        self.processed_data = processed_df
        print("✅ Data preprocessing completed")
        return processed_df

    def calculate_esg_scores(self, df):
        """Calculate comprehensive ESG scores"""
        print("📈 Calculating ESG scores...")
        scored_df = df.copy()

        # Normalization function
        def normalize_series(series, reverse=False):
            if reverse:
                return 100 * (series.max() - series) / (series.max() - series.min())
            else:
                return 100 * (series - series.min()) / (series.max() - series.min())

        # Environmental Score (40%)
        env_metrics = {
            'carbon_intensity': 0.25,
            'renewable_energy_pct': 0.25,
            'waste_reduction_pct': 0.20,
            'recycling_rate': 0.20,
            'water_usage_ml': 0.10
        }

        env_score = 0
        for metric, weight in env_metrics.items():
            if metric in ['carbon_intensity', 'water_usage_ml']:
                normalized = normalize_series(scored_df[metric], reverse=True)
            else:
                normalized = normalize_series(scored_df[metric])
            env_score += normalized * weight

        scored_df['environmental_score'] = env_score

        # Social Score (30%)
        social_metrics = {
            'employee_satisfaction': 0.25,
            'gender_diversity_pct': 0.20,
            'training_hours_employee': 0.15,
            'work_safety_index': 0.20,
            'community_investment_millions': 0.10,
            'employee_turnover_pct': 0.10
        }

        social_score = 0
        for metric, weight in social_metrics.items():
            if metric == 'employee_turnover_pct':
                normalized = normalize_series(scored_df[metric], reverse=True)
            else:
                normalized = normalize_series(scored_df[metric])
            social_score += normalized * weight

        scored_df['social_score'] = social_score

        # Governance Score (30%)
        gov_metrics = {
            'board_diversity_pct': 0.25,
            'independent_directors_pct': 0.25,
            'ethics_compliance_score': 0.20,
            'shareholder_rights_score': 0.15,
            'transparency_index': 0.15
        }

        governance_score = 0
        for metric, weight in gov_metrics.items():
            normalized = normalize_series(scored_df[metric])
            governance_score += normalized * weight

        scored_df['governance_score'] = governance_score

        # Overall ESG Score
        scored_df['overall_esg_score'] = (
                scored_df['environmental_score'] * 0.4 +
                scored_df['social_score'] * 0.3 +
                scored_df['governance_score'] * 0.3
        )

        # ESG Ratings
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

        print("✅ ESG scoring completed")
        return scored_df

    def perform_benchmarking(self, df):
        """Perform sector benchmarking"""
        print("📊 Performing benchmarking analysis...")

        # Sector benchmarks
        sector_benchmarks = df.groupby('sector').agg({
            'overall_esg_score': ['mean', 'std', 'min', 'max'],
            'environmental_score': 'mean',
            'social_score': 'mean',
            'governance_score': 'mean'
        }).round(2)

        sector_benchmarks.columns = ['_'.join(col).strip() for col in sector_benchmarks.columns.values]
        sector_benchmarks = sector_benchmarks.reset_index()

        # Rankings
        df['sector_rank'] = df.groupby('sector')['overall_esg_score'].rank(ascending=False, method='dense')
        df['overall_rank'] = df['overall_esg_score'].rank(ascending=False, method='dense')

        # Performance categories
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

    def create_visualizations(self, df):
        """Create and save all visualizations"""
        print("🎨 Creating visualizations...")

        # 1. ESG Score Distribution
        plt.figure(figsize=(12, 8))
        plt.hist(df['overall_esg_score'], bins=15, alpha=0.7, color='lightgreen', edgecolor='black')
        plt.axvline(df['overall_esg_score'].mean(), color='red', linestyle='--',
                    label=f'Mean: {df["overall_esg_score"].mean():.1f}')
        plt.xlabel('Overall ESG Score')
        plt.ylabel('Frequency')
        plt.title('Distribution of Overall ESG Scores')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/esg_score_distribution.png', dpi=300, bbox_inches='tight')
        plt.close()

        # 2. ESG Scores by Sector
        plt.figure(figsize=(12, 8))
        sector_scores = df.groupby('sector')['overall_esg_score'].mean().sort_values(ascending=False)
        plt.bar(range(len(sector_scores)), sector_scores.values, color='skyblue')
        plt.xticks(range(len(sector_scores)), sector_scores.index, rotation=45)
        plt.title('Average ESG Score by Sector')
        plt.ylabel('Average ESG Score')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/esg_scores_by_sector.png', dpi=300, bbox_inches='tight')
        plt.close()

        # 3. ESG Pillar Comparison
        plt.figure(figsize=(10, 6))
        pillar_means = [df['environmental_score'].mean(), df['social_score'].mean(), df['governance_score'].mean()]
        pillars = ['Environmental', 'Social', 'Governance']
        plt.bar(pillars, pillar_means, color=['green', 'blue', 'purple'], alpha=0.7)
        plt.title('Average Scores by ESG Pillar')
        plt.ylabel('Average Score')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/esg_pillar_comparison.png', dpi=300, bbox_inches='tight')
        plt.close()

        # 4. Top 10 Companies
        plt.figure(figsize=(12, 8))
        top_companies = df.nlargest(10, 'overall_esg_score')[['company_name', 'overall_esg_score']]
        plt.barh(range(len(top_companies)), top_companies['overall_esg_score'], color='lightcoral')
        plt.yticks(range(len(top_companies)), top_companies['company_name'])
        plt.xlabel('ESG Score')
        plt.title('Top 10 Companies by ESG Score')
        plt.gca().invert_yaxis()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/top_10_companies.png', dpi=300, bbox_inches='tight')
        plt.close()

        # 5. ESG Rating Distribution
        plt.figure(figsize=(10, 8))
        rating_counts = df['esg_rating'].value_counts()
        plt.pie(rating_counts.values, labels=rating_counts.index, autopct='%1.1f%%', startangle=90)
        plt.title('ESG Rating Distribution')
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/esg_rating_distribution.png', dpi=300, bbox_inches='tight')
        plt.close()

        # 6. Correlation Heatmap
        plt.figure(figsize=(12, 8))
        corr_columns = ['overall_esg_score', 'environmental_score', 'social_score', 'governance_score',
                        'market_cap_billions', 'carbon_intensity', 'employee_satisfaction']
        correlation_matrix = df[corr_columns].corr()
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, square=True)
        plt.title('ESG Metrics Correlation Heatmap')
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/correlation_heatmap.png', dpi=300, bbox_inches='tight')
        plt.close()

        # 7. Comprehensive Dashboard
        self.create_dashboard(df)

        print("✅ All visualizations saved successfully!")

    def create_dashboard(self, df):
        """Create comprehensive dashboard"""
        fig, axes = plt.subplots(2, 3, figsize=(20, 12))

        # Plot 1: Score Distribution
        axes[0, 0].hist(df['overall_esg_score'], bins=15, alpha=0.7, color='lightgreen', edgecolor='black')
        axes[0, 0].axvline(df['overall_esg_score'].mean(), color='red', linestyle='--')
        axes[0, 0].set_xlabel('ESG Score')
        axes[0, 0].set_ylabel('Frequency')
        axes[0, 0].set_title('ESG Score Distribution')
        axes[0, 0].grid(True, alpha=0.3)

        # Plot 2: Sector Performance
        sector_scores = df.groupby('sector')['overall_esg_score'].mean().sort_values(ascending=False)
        axes[0, 1].bar(range(len(sector_scores)), sector_scores.values, color='skyblue')
        axes[0, 1].set_xticks(range(len(sector_scores)))
        axes[0, 1].set_xticklabels(sector_scores.index, rotation=45)
        axes[0, 1].set_title('Sector Performance')
        axes[0, 1].set_ylabel('Average Score')
        axes[0, 1].grid(True, alpha=0.3)

        # Plot 3: Pillar Scores
        pillar_means = [df['environmental_score'].mean(), df['social_score'].mean(), df['governance_score'].mean()]
        pillars = ['Environmental', 'Social', 'Governance']
        axes[0, 2].bar(pillars, pillar_means, color=['green', 'blue', 'purple'], alpha=0.7)
        axes[0, 2].set_title('ESG Pillar Scores')
        axes[0, 2].set_ylabel('Average Score')
        axes[0, 2].grid(True, alpha=0.3)

        # Plot 4: Top Companies
        top_companies = df.nlargest(8, 'overall_esg_score')
        axes[1, 0].barh(range(len(top_companies)), top_companies['overall_esg_score'], color='lightcoral')
        axes[1, 0].set_yticks(range(len(top_companies)))
        axes[1, 0].set_yticklabels(top_companies['company_name'])
        axes[1, 0].set_xlabel('ESG Score')
        axes[1, 0].set_title('Top 8 Companies')
        axes[1, 0].grid(True, alpha=0.3)

        # Plot 5: Rating Distribution
        rating_counts = df['esg_rating'].value_counts()
        axes[1, 1].pie(rating_counts.values, labels=rating_counts.index, autopct='%1.1f%%', startangle=90)
        axes[1, 1].set_title('Rating Distribution')

        # Plot 6: Performance Categories
        perf_counts = df['performance_category'].value_counts()
        axes[1, 2].bar(perf_counts.index, perf_counts.values, color=['green', 'orange', 'red'])
        axes[1, 2].set_title('Performance Categories')
        axes[1, 2].set_ylabel('Number of Companies')
        axes[1, 2].grid(True, alpha=0.3)

        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/comprehensive_dashboard.png', dpi=300, bbox_inches='tight')
        plt.close()

    def generate_report(self, df, sector_benchmarks):
        """Generate comprehensive analysis report"""
        print("📑 Generating analysis report...")

        report_content = f"""
GREENLENS ESG ANALYSIS REPORT
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'=' * 60}

EXECUTIVE SUMMARY:
• Total Companies Analyzed: {len(df)}
• Sectors Covered: {df['sector'].nunique()}
• Average ESG Score: {df['overall_esg_score'].mean():.1f}
• Score Range: {df['overall_esg_score'].min():.1f} - {df['overall_esg_score'].max():.1f}

TOP 5 ESG PERFORMERS:
"""

        top_5 = df.nlargest(5, 'overall_esg_score')
        for _, row in top_5.iterrows():
            report_content += f"• {row['company_name']} ({row['sector']}): {row['overall_esg_score']:.1f} - {row['esg_rating']}\n"

        report_content += f"""
SECTOR PERFORMANCE:
"""
        for sector in df['sector'].unique():
            sector_data = df[df['sector'] == sector]
            report_content += f"• {sector}: Avg = {sector_data['overall_esg_score'].mean():.1f}, Companies = {len(sector_data)}, Best = {sector_data['overall_esg_score'].max():.1f}\n"

        report_content += f"""
PERFORMANCE CATEGORIES:
"""
        perf_summary = df['performance_category'].value_counts()
        for category, count in perf_summary.items():
            report_content += f"• {category}: {count} companies\n"

        # Save report
        with open(f'{self.output_dir}/esg_analysis_report.txt', 'w') as f:
            f.write(report_content)

        print("✅ Analysis report generated successfully!")
        return report_content

    def export_results(self, df, sector_benchmarks):
        """Export all results to files"""
        print("💾 Exporting results...")

        # Export data
        df.to_csv(f'{self.output_dir}/esg_analysis_results.csv', index=False)
        sector_benchmarks.to_csv(f'{self.output_dir}/sector_benchmarks.csv', index=False)

        # Create summary statistics
        summary_stats = df.describe()
        summary_stats.to_csv(f'{self.output_dir}/summary_statistics.csv')

        print("✅ All results exported successfully!")

    def run_complete_analysis(self):
        """Run complete ESG analysis pipeline"""
        print("🚀 Starting Complete ESG Analysis...")
        print("=" * 60)

        try:
            # Step 1: Create sample data
            raw_data = self.create_sample_data()

            # Step 2: Preprocess data
            processed_data = self.preprocess_data(raw_data)

            # Step 3: Calculate ESG scores
            scored_data = self.calculate_esg_scores(processed_data)

            # Step 4: Benchmarking analysis
            final_data, sector_benchmarks = self.perform_benchmarking(scored_data)

            # Step 5: Create visualizations
            self.create_visualizations(final_data)

            # Step 6: Generate report
            self.generate_report(final_data, sector_benchmarks)

            # Step 7: Export results
            self.export_results(final_data, sector_benchmarks)

            # Display completion message
            self.display_results_summary(final_data)

        except Exception as e:
            print(f"❌ Error during analysis: {e}")
            return False

        return True

    def display_results_summary(self, df):
        """Display results summary"""
        print("\n" + "=" * 60)
        print("🎉 ESG ANALYSIS COMPLETED SUCCESSFULLY!")
        print("=" * 60)

        print(f"\n📊 ANALYSIS SUMMARY:")
        print(f"   • Companies Analyzed: {len(df)}")
        print(f"   • Average ESG Score: {df['overall_esg_score'].mean():.1f}")
        print(f"   • Highest Score: {df['overall_esg_score'].max():.1f}")
        print(f"   • Lowest Score: {df['overall_esg_score'].min():.1f}")

        print(f"\n🏆 TOP PERFORMER:")
        top_company = df.nlargest(1, 'overall_esg_score').iloc[0]
        print(
            f"   • {top_company['company_name']} - Score: {top_company['overall_esg_score']:.1f} ({top_company['esg_rating']})")

        print(f"\n📁 OUTPUT FILES SAVED IN: {self.output_dir}/")
        print(f"   📊 Visualizations:")
        print(f"      - esg_score_distribution.png")
        print(f"      - esg_scores_by_sector.png")
        print(f"      - esg_pillar_comparison.png")
        print(f"      - top_10_companies.png")
        print(f"      - comprehensive_dashboard.png")
        print(f"   📄 Data Files:")
        print(f"      - esg_analysis_results.csv")
        print(f"      - sector_benchmarks.csv")
        print(f"      - summary_statistics.csv")
        print(f"      - esg_analysis_report.txt")

        print(f"\n📍 Full path: {os.path.abspath(self.output_dir)}")
        print("\n✨ Analysis complete! Check the output folder for all results.")


def main():
    """Main function to run the ESG Analysis App"""
    print("🌿 GREENLENS ESG ANALYSIS APPLICATION")
    print("=" * 50)

    # Create app instance
    app = ESGAnalysisApp()

    # Run complete analysis
    success = app.run_complete_analysis()

    if success:
        print("\n✅ Application finished successfully!")
    else:
        print("\n❌ Application encountered errors!")

    # Wait for user input before closing
    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()


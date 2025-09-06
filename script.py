import pandas as pd
import numpy as np

# --- Configuration: Define Weights for Risk Pillars ---
# These weights represent the strategic importance of each pillar.
# They should sum to 1.0.
# For example, in a volatile market, you might increase the weight for 'product_availability'.
PILLAR_WEIGHTS = {
    'financial_stability': 0.25,
    'product_availability': 0.30,
    'dependency': 0.20,
    'risk_management_posture': 0.25
}

def validate_weights():
    """Checks if the defined weights sum to 1.0."""
    total_weight = sum(PILLAR_WEIGHTS.values())
    if not np.isclose(total_weight, 1.0):
        raise ValueError(f"Pillar weights must sum to 1.0, but currently sum to {total_weight}")

def get_supplier_data():
    """
    Creates a sample DataFrame of supplier data.
    In a real-world application, this data would come from a database, CSV file, or API.
    Scores are on a scale of 1 (worst) to 10 (best).
    """
    data = {
        'supplier_id': [f'SUP-{101+i}' for i in range(12)],
        'supplier_name': [
            'Global Pharma', 'Vital Components Inc.', 'MedSource Logistics', 'Precision Labs',
            'Health-First Materials', 'Bio-Tech Solutions', 'Core Medical Packaging', 'Pharma-Grade Supplies',
            'Sterling Instruments', 'Unity Chemicals', 'Safe-Ship Partners', 'Innovate Med-Devices'
        ],
        # Scores for each of the four pillars
        'financial_stability': [8, 9, 6, 7, 9, 5, 8, 4, 7, 6, 9, 8],
        'product_availability': [7, 8, 8, 9, 6, 7, 5, 6, 8, 7, 9, 9],
        'dependency': [5, 4, 8, 6, 7, 9, 6, 8, 5, 7, 4, 6],
        'risk_management_posture': [8, 7, 7, 8, 5, 6, 7, 5, 8, 6, 9, 7]
    }
    return pd.DataFrame(data)

def calculate_risk_score(row):
    """
    Calculates the weighted risk score for a single supplier (a row in the DataFrame).
    """
    weighted_score = (
        row['financial_stability'] * PILLAR_WEIGHTS['financial_stability'] +
        row['product_availability'] * PILLAR_WEIGHTS['product_availability'] +
        row['dependency'] * PILLAR_WEIGHTS['dependency'] +
        row['risk_management_posture'] * PILLAR_WEIGHTS['risk_management_posture']
    )
    return round(weighted_score, 2)

def categorize_risk(score):
    """
    Categorizes suppliers into risk tiers based on their score.
    - High Score (> 7.5) is better, meaning Low Risk.
    - Low Score (< 5.0) is worse, meaning High Risk.
    """
    if score >= 7.5:
        return 'Low Risk'
    elif 5.0 <= score < 7.5:
        return 'Medium Risk'
    else:
        return 'High Risk'

def suggest_inventory_action(risk_category):
    """
    Suggests a procurement/inventory strategy based on the supplier's risk category.
    """
    if risk_category == 'Low Risk':
        return 'Standard safety stock. Eligible for lean principles.'
    elif risk_category == 'Medium Risk':
        return 'Increase safety stock by 25%. Monitor closely.'
    else: # High Risk
        return 'Increase safety stock by 50%. Actively seek alternate suppliers.'


def main():
    """
    Main function to run the supply chain risk analysis.
    """
    print("--- MediCrystals Co. Supply Chain Risk Analysis ---")

    # 1. Validate configuration
    try:
        validate_weights()
    except ValueError as e:
        print(f"Configuration Error: {e}")
        return

    # 2. Load supplier data
    suppliers_df = get_supplier_data()
    print(f"\nAnalyzing {len(suppliers_df)} suppliers...")

    # 3. Calculate weighted risk scores for each supplier
    suppliers_df['risk_score'] = suppliers_df.apply(calculate_risk_score, axis=1)

    # 4. Categorize suppliers based on risk score
    suppliers_df['risk_category'] = suppliers_df['risk_score'].apply(categorize_risk)

    # 5. Suggest inventory management actions
    suppliers_df['suggested_action'] = suppliers_df['risk_category'].apply(suggest_inventory_action)

    # 6. Display the final report
    # Sorting by risk score to easily identify the highest and lowest risk suppliers
    final_report = suppliers_df.sort_values(by='risk_score', ascending=False)

    print("\n--- Supplier Risk Assessment Report ---")
    print(final_report[['supplier_name', 'risk_score', 'risk_category', 'suggested_action']].to_string(index=False))
    print("\nAnalysis complete. The report above provides a prioritized list of suppliers based on calculated risk.")


if __name__ == '__main__':
    main()

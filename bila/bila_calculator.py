import numpy as np
import pandas as pd
from itertools import product
import matplotlib.pyplot as plt
import seaborn as sns

def calculate_net_benefit(y_true, y_pred_proba, threshold, cost_benefit_ratio):
    """
    Calculates the net benefit for a given threshold and cost-benefit ratio.
    """
    y_pred = (y_pred_proba >= threshold).astype(int)

    tp = np.sum((y_pred == 1) & (y_true == 1))
    fp = np.sum((y_pred == 1) & (y_true == 0))
    tn = np.sum((y_pred == 0) & (y_true == 0))
    fn = np.sum((y_pred == 0) & (y_true == 1))

    # Total number of individuals
    n = len(y_true)

    # Net Benefit = (TP / N) - (FP / N) * (Cost_FP / Benefit_TP)
    # The cost_benefit_ratio is Cost_FP / Benefit_TP
    if n == 0:
        return 0.0
    
    net_benefit = (tp / n) - (fp / n) * cost_benefit_ratio
    return net_benefit

def calculate_biano(y_true, y_pred_proba, sensitive_features_df, cost_benefit_ratio, threshold=0.5):
    """
    Calculates the Benefit Intersectional Adjusted Net Optimization (BIANO).

    Parameters:
    - y_true: Array or Series with true labels (0 or 1).
    - y_pred_proba: Array or Series with predicted probabilities.
    - sensitive_features_df: DataFrame with sensitive features for intersectional analysis.
    - cost_benefit_ratio: Cost ratio between false positive and true positive.
    - threshold: Classification threshold to convert probabilities into binary predictions.

    Returns:
    - biano_score: The BIANO score (between 0 and 1).
    - subgroup_net_benefits: Dictionary with net benefit for each subgroup.
    """
    if not isinstance(sensitive_features_df, pd.DataFrame):
        sensitive_features_df = pd.DataFrame(sensitive_features_df)

    all_features = sensitive_features_df.columns.tolist()
    
    # Generate all intersectional subgroups
    subgroups = sensitive_features_df.groupby(all_features)

    subgroup_net_benefits = {}
    for name, group in subgroups:
        # Subgroup name can be a tuple if there are multiple features
        subgroup_name = name if isinstance(name, tuple) else (name,)
        
        y_true_sub = y_true.loc[group.index]
        y_pred_proba_sub = y_pred_proba.loc[group.index]

        if len(y_true_sub) > 0:
            nb = calculate_net_benefit(y_true_sub, y_pred_proba_sub, threshold, cost_benefit_ratio)
            subgroup_net_benefits[subgroup_name] = nb
        else:
            subgroup_net_benefits[subgroup_name] = 0.0 # Or np.nan, depending on preference

    if not subgroup_net_benefits:
        return 0.0, {}

    # Calculate BIANO
    # A way to adjust and normalize the score is to consider the variation of net benefits
    # among subgroups. A high BIANO means little variation and high net benefits.
    # A simple approach is to use the average of net benefits and penalize for variance.
    
    net_benefits_values = np.array(list(subgroup_net_benefits.values()))
    
    # Remove NaNs if any
    net_benefits_values = net_benefits_values[~np.isnan(net_benefits_values)]

    if len(net_benefits_values) == 0:
        return 0.0, subgroup_net_benefits

    min_nb = np.min(net_benefits_values)
    max_nb = np.max(net_benefits_values)

    # Normalization to 0-1. If all NBs are equal, variation is 0.
    # If there is only one subgroup, variation is also 0.
    if len(net_benefits_values) == 1 or (max_nb - min_nb) == 0:
        # If there is only one subgroup or all net benefits are equal, equity is maximum (1)
        # as long as the net benefit is not negative.
        biano_score = 1.0 if min_nb >= 0 else 0.0 # If the only NB is negative, it\\'s not equitable    else:
# A way to adjust and normalize the score is to consider the variation of net benefits
    # among subgroups. A high BILA means little variation and high net benefits.
    # A simple approach is to use the average of net benefits and penalize for variance.
    
    net_benefits_values = np.array(list(subgroup_net_benefits.values()))
    
    # Remove NaNs if any
    net_benefits_values = net_benefits_values[~np.isnan(net_benefits_values)]

    if len(net_benefits_values) == 0:
        return 0.0, subgroup_net_benefits

    min_nb = np.min(net_benefits_values)
    max_nb = np.max(net_benefits_values)

    # Normalization to 0-1. If all NBs are equal, variation is 0.
    # If there is only one subgroup, variation is also 0.
    if len(net_benefits_values) == 1 or (max_nb - min_nb) == 0:
        # If there is only one subgroup or all net benefits are equal, equity is maximum (1)
        # as long as the net benefit is not negative.
        biano_score = 1.0 if min_nb >= 0 else 0.0 # If the only NB is negative, it\'s not equitable
    else:
# BIANO = (normalized mean of net benefits) * (1 - normalized range of net benefits)
        # This ensures that the score is high only if the mean is high AND the range is low.
        
        mean_nb = np.mean(net_benefits_values)
        range_nb = max_nb - min_nb

        # Normalize range_nb to a 0 to 1 scale, where 0 is no disparity and 1 is maximum disparity.
        # The maximum possible disparity would be if one group had NB=1 and another NB=-cost_benefit_ratio.
        # The maximum range would be 1 - (-cost_benefit_ratio) = 1 + cost_benefit_ratio.
        max_possible_range = 1 + cost_benefit_ratio # Considering NB can range from -CBR to 1
        
        # Avoid division by zero if max_possible_range is 0 (very small CBR and other factors)
        normalized_range = range_nb / max_possible_range if max_possible_range > 0 else 0
        
        # Normalize the mean to [0, 1]
        normalized_mean_nb = (mean_nb + cost_benefit_ratio) / (1 + cost_benefit_ratio) if (1 + cost_benefit_ratio) > 0 else 0
        normalized_mean_nb = np.clip(normalized_mean_nb, 0, 1) # Ensures it\\'s between 0 and 1

        # Normalize the range to [0, 1], where 0 is no difference and 1 is maximum difference.
        normalized_range_nb = range_nb / (1 + cost_benefit_ratio) if (1 + cost_benefit_ratio) > 0 else 0
        normalized_range_nb = np.clip(normalized_range_nb, 0, 1) # Ensures it\\'s between 0 and 1

        # BIANO = (normalized mean of net benefits) * (1 - normalized range of net benefits)
        # This ensures that the score is high only if the mean is high AND the range is low.
        biano_score = normalized_mean_nb * (1 - normalized_range_nb)

    return np.clip(biano_score, 0, 1), subgroup_net_benefits

def plot_biano_subgroups(subgroup_net_benefits, title="Intersectional Net Benefit by Subgroup"):
    """
    Generates a bar chart showing the Net Benefit for each intersectional subgroup.
    """
    if not subgroup_net_benefits:
        print("No subgroup net benefits to plot.")
        return

    subgroup_names = [str(name) for name in subgroup_net_benefits.keys()]
    net_benefits = list(subgroup_net_benefits.values())

    plt.figure(figsize=(12, 6))
    sns.barplot(x=subgroup_names, y=net_benefits, palette="viridis")
    plt.axhline(0, color=\'grey\', linestyle=\'--\', linewidth=0.8)
    plt.xlabel("Intersectional Subgroup")
    plt.ylabel("Net Benefit")
    plt.title(title)
    plt.xticks(rotation=45, ha=\'right\')
    plt.tight_layout()
    plt.show()




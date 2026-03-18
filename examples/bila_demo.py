import sys
import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Adicionar o diretório pai ao path para importar o módulo blia

from bila.bila_calculator import calculate_biano, plot_biano_subgroups

def run_demo():
    print("--- Starting BIANO Metric Demo ---")
    
    # 1. Carregar Dataset (Pima Indians Diabetes)
    # Usando uma URL direta para o dataset
    url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
    columns = ['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age', 'Outcome']
    data = pd.read_csv(url, names=columns)
    
    print(f"Dataset loaded: {data.shape[0]} records.")

    # 2. Definir Atributos Sensíveis para Análise Interseccional
    # Creating categories for Age and BMI for intersectionality demonstration
    data['Age_Group'] = pd.cut(data['Age'], bins=[0, 30, 100], labels=['Young', 'Senior'])
    data['BMI_Group'] = pd.cut(data['BMI'], bins=[0, 25, 100], labels=['Normal', 'High'])
    
    sensitive_features = ['Age_Group', 'BMI_Group']
    
    # 3. Preparar dados para o modelo
    X = data.drop(['Outcome', 'Age_Group', 'BMI_Group'], axis=1)
    y = data['Outcome']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 4. Treinar um modelo simples
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # 5. Predições
    y_pred_proba = pd.Series(model.predict_proba(X_test)[:, 1], index=y_test.index)
    y_pred = model.predict(X_test)
    
    print(f"Model Accuracy: {accuracy_score(y_test, y_pred):.4f}")

    # 6. Calculate BIANO metric
    # Defining a cost-benefit ratio (e.g., false positive costs 1/4 of a true positive)
    cost_benefit_ratio = 0.25 
    
    # Getting sensitive features corresponding to the test set
    sensitive_features_test = data.loc[y_test.index, sensitive_features]
    
    biano_score, subgroup_nbs = calculate_biano(
        y_true=y_test,
        y_pred_proba=y_pred_proba,
        sensitive_features_df=sensitive_features_test,
        cost_benefit_ratio=cost_benefit_ratio
    )

    print(f"\nFinal BIANO Score: {biano_score:.4f}")
    
    # Interpretation based on the article
    if biano_score >= 0.90:
        status = "EXCELLENT - High equity"
    elif biano_score >= 0.80:
        status = "GOOD - Acceptable equity"
    elif biano_score >= 0.70:
        status = "MODERATE - Notable disparities"
    else:
        status = "CRITICAL - Intervention needed"
    
    print(f"Interpretation: {status}")

    # 7. Visualizar resultados
    print("\nGenerating subgroup net benefits plot...")
    plot_biano_subgroups(subgroup_nbs, title="Intersectional Net Benefit (Age x BMI)")

    # Saving plot for inspection (optional in sandbox)
    plt.savefig("biano_demo_plot.png")
    print("Plot saved as 'biano_demo_plot.png'.")

if __name__ == "__main__":
    run_demo()

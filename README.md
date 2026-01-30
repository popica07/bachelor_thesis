# Estimation of Building Degradation Index under Seismic Actions using Machine Learning

This repository contains the software implementation and experimental analysis developed for the **Bachelor’s Thesis** entitled:

**“Estimation of Building Degradation Index under Seismic Actions using Machine Learning”**

The thesis was completed at the **National University of Science and Technology Politehnica Bucharest**,  
Faculty of Automatic Control and Computers, Department of Automation and Industrial Informatics.

---

## Abstract

Seismic events pose a major threat to building safety, infrastructure stability, and human life. Traditional methods for evaluating structural degradation are often time-consuming, costly, and require extensive expert involvement. This project proposes an **automatic, data-driven approach** for estimating the **building degradation index** under seismic actions using **supervised machine learning techniques**.

By leveraging real structural data and modern regression algorithms, the proposed method aims to provide **fast, scalable, and accurate estimations**, suitable for large-scale structural risk assessment.

---

## Problem Description

The **degradation index** is a continuous numerical value that reflects the resistance level of a building after seismic excitation. Estimating this index accurately is essential for:

- Structural risk classification  
- Seismic vulnerability assessment  
- Civil protection and prevention strategies  

Classical engineering approaches rely on complex simulations and expert-driven evaluations, which are difficult to scale. This thesis explores whether **machine learning models can learn nonlinear relationships** between building characteristics and their degradation response.

---

## Dataset

The dataset consists of **real structural and geometric building features**, provided by the **Technical University of Civil Engineering of Bucharest**, and includes:

- Number of floors  
- Structural geometry parameters  
- Construction-related attributes  
- Seismically relevant characteristics  

The target variable (ground truth degradation index) was previously computed using traditional engineering methods.

---

## Methodology

The problem is formulated as a **supervised regression task**.  
The complete pipeline includes:

1. **Data preprocessing**
   - Handling missing values
   - Feature normalization and scaling
   - Dataset splitting (training / testing)

2. **Machine Learning models**
   - Linear Regression
   - k-Nearest Neighbors (KNN)
   - Random Forest Regressor

3. **Feature importance analysis**
   - Morris sensitivity method (via SALib)
   - Identification of the most influential building attributes

4. **Model evaluation**
   - R² (Coefficient of Determination)
   - Mean Absolute Error (MAE)

---

## Algorithms Used

### Linear Regression
Used as a baseline model to evaluate linear relationships between input features and degradation index. While interpretable, its performance is limited for nonlinear dependencies.

### k-Nearest Neighbors (KNN)
A distance-based regression approach that estimates degradation based on similarity to nearby samples. Sensitive to normalization and dataset size.

### Random Forest
An ensemble-based nonlinear model that combines multiple decision trees. It demonstrated strong performance, robustness to noise, and reduced overfitting.

---

## Feature Selection – Morris Method

To improve interpretability and reduce dimensionality, the **Morris sensitivity analysis** was applied.  
This method identifies features with the highest influence on the degradation index, enabling:

- Reduced model complexity  
- Improved generalization  
- Better understanding of structural relevance  

---

## Results

Key findings include:

- Random Forest achieved the **best overall performance** in terms of R² and MAE.
- Feature selection significantly improved stability and interpretability.
- Machine learning models successfully captured **nonlinear structural behavior**.
- The proposed pipeline scales efficiently for large numbers of buildings.

---

## Technologies Used

- **Python**
- **NumPy**
- **Pandas**
- **Scikit-learn**
- **Matplotlib**
- **SALib**
- **Pickle** (model persistence)

---

## Project Structure


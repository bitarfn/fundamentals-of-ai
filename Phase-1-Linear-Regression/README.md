# Phase 1 - Linear Regression


Implementation of a Linear Regression model using Stochastic Gradient Descent (SGD) from scratch as part of the **Fundamentals and Applications of Artificial Intelligence** course.


## Overview


The goal of this project is to build a Linear Regression model for predicting asteroid diameter using orbital and physical features from the NASA JPL asteroid dataset.


The project includes data preprocessing, exploratory data analysis, feature encoding, feature scaling, model training, evaluation, and an improved version of SGD using Momentum.


The main regression model is implemented from scratch using NumPy.


## Dataset


The project uses the NASA JPL asteroid dataset.


The target variable is:


- `diameter` - asteroid diameter


The dataset contains orbital and physical characteristics of asteroids. Relevant features are selected and preprocessed before training the regression model.


The dataset itself is not included in this repository.


## Data Preprocessing


The following preprocessing steps are performed:


- Loading the dataset using Pandas
- Inspecting the dataset structure and statistical information
- Checking for missing values
- Removing the irrelevant `full_name` column
- Separating input features and the target variable
- Splitting the data into training and test sets
- Encoding categorical features
- Standardizing numerical features


The dataset is split into training and test sets using an 80/20 ratio with `random_state=42`.


## Exploratory Data Analysis


Exploratory data analysis is performed to investigate the relationships between asteroid diameter and different features.


The analysis includes:


- Statistical analysis of the dataset
- Correlation analysis
- Scatter plots
- Diameter vs. Absolute Magnitude (`H`)
- Diameter vs. Perihelion Distance (`q`)
- Diameter vs. Earth Minimum Orbit Intersection Distance (`moid`)
- Correlation heatmap


These visualizations help analyze the relationships between the target variable and the available features.


## Model Implementation


A Linear Regression model is implemented using Stochastic Gradient Descent.


Instead of using a ready-made regression estimator, the main regression model is implemented from scratch using NumPy.


The `SGDRegressorScratch` implementation includes:


- Weight initialization
- Bias initialization
- Mini-batch training
- Gradient calculation
- Parameter updates
- Cost calculation
- Training history
- Prediction


## Stochastic Gradient Descent


Stochastic Gradient Descent is used to minimize the Mean Squared Error cost function.


During training, the model updates its parameters based on the calculated gradients.


The training process is repeated for a specified number of epochs, and the cost during training is recorded to analyze the convergence of the model.


## Model Evaluation


How to Run

Open main.ipynb using Jupyter Notebook, JupyterLab, or VS Code.

Make sure the NASA JPL dataset is available in the expected location before running the notebook.

Run the notebook cells in order to perform:

Data loading
Data preprocessing
Exploratory data analysis
Feature encoding and scaling
Model training
Model evaluation
SGD with Momentum
Comparison of the optimization methods
Project Structure
Phase-1-Linear-Regression/
│
├── main.ipynb
└── README.md
My Contribution

The following parts were implemented as part of my coursework:

Data preprocessing
Exploratory data analysis
Feature selection and preparation
Categorical feature encoding
Feature scaling
Linear Regression using Stochastic Gradient Descent
Model training
Model evaluation
SGD with Momentum
Comparison of the optimization methods

The project was developed based on the requirements and modeling guidelines provided as part of the course.

Course

Fundamentals and Applications of Artificial Intelligence
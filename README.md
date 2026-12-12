# Student Depression Prediction

**CS506 Final Project**

**Presentation:** 

## 1. Project Overview

The goal of this project is to use machine learning to predict whether or not a student has depression based on different characteristics, such as their demographic background, academic performance, living situation, relationships, and health condition.

I used two classification models, Decision Tree and Naive Bayes, to see how well they could predict depression and compare their results.

## 2. Data Source and Collection Method

The Student Depression Dataset was obtained from [Mendeley Data](https://data.mendeley.com/datasets/xn9cb5zpgg/2).

The data was collected through a survey using Google Forms. The participants were students between the ages of 17 and 28.

The dataset contains 4,464 rows and 13 columns, including 12 predictor variables and the target variable, `Depression`.

## 3. Data Exploration and Cleaning

I started by looking at the dataset's shape, data types, summary statistics, missing values, and duplicate rows.

No missing values or duplicate rows were found, so no changes needed to be made to the dataset.

I also looked at the distribution of the target variable to see how many students were classified as having depression compared to those who were not.

I created a bar chart to compare depression rates across different relationship statuses.

## 4. Feature Selection and Preprocessing

All 12 available predictor variables were selected because they represent different aspects of students' demographic backgrounds, academic performance, living situations, and health conditions.

The goal was to predict the target variable, `Depression`, which indicates whether or not a student has depression.

Since some of the variables were categorical, I used one-hot encoding to convert them into numerical values so they could be used by the models.

I split the dataset into 80% training data and 20% testing data. I used `random_state=42` so the results could be reproduced. I also used stratification to keep approximately the same proportion of students with and without depression in both sets.

## 5. Models and Experiments

I used two classification models: Decision Tree and Naive Bayes.

- **Decision Tree:** I chose this model because it can identify patterns in the data and show which features are most important for making predictions.
- **Naive Bayes:** I used this as a second model to compare its results with the Decision Tree.

I also conducted a few additional experiments:

**Removing Health Condition**

After seeing that health condition was the most important feature in the Decision Tree model, I decided to remove it and train both models again. This allowed me to see how much the models depended on that feature.

**Decision Tree Hyperparameters**

I tested two different settings to see how limiting the complexity of the Decision Tree would affect its performance:
- `max_depth=3`
- `min_samples_split=20`

**Health Condition Only**

I also trained a Decision Tree using only the health condition variable. This was done to see how well that single feature could predict depression on its own.

## 6. Results and Evaluation

I evaluated the models using accuracy, precision, recall, and F1-score.

The accuracy results are shown below:

| Model / Experiment | Accuracy |
|---|---:|
| Decision Tree (All Features) | 99.66% |
| Decision Tree (Without Health Condition) | 66.41% |
| Decision Tree (Health Condition Only) | 89.70% |
| Naive Bayes (All Features) | 94.29% |
| Naive Bayes (Without Health Condition) | 70.88% |

The Decision Tree had the highest accuracy when all 12 features were included. However, both models performed much worse after removing health condition.

The Decision Tree trained using only health condition still achieved 89.70% accuracy. This shows how much the models rely on this feature when predicting depression.

I also tested different Decision Tree settings. Both limiting the maximum depth and increasing the minimum number of samples needed to split a node resulted in lower accuracy compared to the default model.

## 7. Visualizations

I created three main visualizations:

- **Depression Rate by Relationship Status:** Shows the percentage of students with depression across different relationship statuses.
- **Top 10 Important Decision Tree Features:** Shows which features were most important when making predictions.
- **Model Accuracy Comparison:** Compares the accuracy of the Decision Tree and Naive Bayes models, both with and without health condition.

## 8. Limitations

One thing I noticed was that health condition had a very strong effect on the model's predictions. Removing this feature caused a significant decrease in accuracy, which suggests that the model relies heavily on it.

This also raises the possibility that health condition overlaps with the depression target variable, which could help explain the unusually high accuracy.

The results should also be interpreted with some caution because the models were only tested using this dataset. Their performance may be different when applied to students from other populations or datasets.

## 9. How to Run the Project

### Requirements

Python 3.11 or later is recommended.

### Install Dependencies

From the project directory, run:

```bash
make install
```

### Run the Notebook

```bash
make run
```

Open `notebooks/analysis.ipynb` to view the data exploration, visualizations, and model experiments.

### Run Tests

```bash
make test
```

The tests check that the dataset loads correctly, contains no missing values, and can be used to train a Decision Tree model.

## 10. GitHub Actions

A GitHub Actions workflow is included in `.github/workflows/tests.yml`. It runs the tests whenever code is pushed to GitHub or a pull request is opened.

## 11. Environment

This project was developed using Python 3.11.7. The required libraries are listed in `requirements.txt`.

## 12. Contributing

To contribute to this project, clone the repository and install the required dependencies. You can make changes to the notebook or project files and run `make test` to check that everything is working correctly.
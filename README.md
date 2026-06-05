

 Observations

 Univariate Analysis

* The majority of passengers are in the age group of **20–40 years**.
* The dataset contains some **missing values**, especially in the age column.
* There are **outliers** present in the age distribution (observed using boxplot).



 Bivariate Analysis

* **Gender vs Survival**: Female passengers have a significantly higher survival rate compared to males.
* **Class vs Survival**: Passengers in **1st class** had higher chances of survival than those in 2nd and 3rd class.



###  Multivariate Analysis

* Pairplot shows relationships between **age, fare, class, and survival**.
* There is a noticeable relationship between **fare and passenger class**.

###  Correlation Analysis

* Heatmap indicates that:

  * **Fare and class are correlated**
  * **Survival is influenced by class and gender**
* No strong correlation between age and survival.



###  Visual Insights

* Histogram shows age distribution is slightly skewed.
* Boxplot highlights presence of outliers.
* Scatterplot indicates a weak relationship between age and fare.
* Countplots clearly show survival differences based on gender and class.



##  Summary of Findings

* **Gender and passenger class** are the most important factors affecting survival.
* **Females** had a much higher survival rate compared to males.
* **First-class passengers** were more likely to survive.
* Most passengers were young adults (20–40 years).
* Some features like age show less influence, while fare and class show moderate relationships.



##  Tools Used

* Python
* Pandas
* Matplotlib
* Seaborn

 Deliverables

* Jupyter Notebook with code and visualizations
* README with observations and summary


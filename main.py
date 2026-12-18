import pandas as pd 
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline 
from sklearn.compose import ColumnTransformer
from sklearn.neighbors import NearestNeighbors
import joblib

#print("All the libaray are imported successfully here")

#importing the dataset : 
file = pd.read_csv("Top Indian Places to Visit-selected-columns.csv")
#Doing the basic EDA here : 
'''print("Basic information about the dataset", file.info(), "Description of the dataset", file.describe(),
"shape of the dataset", file.shape, "missing value and count", file.isnull().sum(), "Unique value in the file", file.nunique(),
"Columns of the dataset", file.columns.to_list(), sep = ("\n"))'''

#droping some unimportant feature here : 
X= file.drop(["Unnamed: 0", 'Name','Establishment Year', 'time needed to visit in hrs', 'Google review rating', 'Entrance Fee in INR'], axis =1)
y = file["Name"]

#print(X.columns, "the target class (y) : ", y, sep=("\n"));

#as being the nearest neighbors first we need to scale the value before spliting the dataset : 

category_feature = X.select_dtypes(include = ["object", "str"]).columns;
numeric_feature = X.select_dtypes(include = ["int", "float"]).columns;

'''print("Category_feature are : ", category_feature, "and the numeric feature are :",  numeric_feature, 
"type of the category_feature are :", type(category_feature), "and the numeric feature is :", 
type(numeric_feature), sep=("\n"))'''

#from the above it drived that there is no numeric feature so we are skiping that one here : 
category_pipeline = Pipeline(steps=([
    ("cat", SimpleImputer(strategy = "most_frequent")),
    ("ca", OneHotEncoder())
]))

preprocessing = ColumnTransformer([
    ("catt", category_pipeline, category_feature)
])

model = Pipeline(steps=([
    ("preprocessing", preprocessing),
    ("model", NearestNeighbors(n_neighbors=3))
]))

model.fit(X)

#Entering the value here : 
sample_date = pd.DataFrame([["Northern", "Delhi", "Delhi", "Tomb"]], columns = X.columns)
X_sample_processed = model.named_steps["preprocessing"].transform(sample_date);
distance, indicies = model.named_steps["model"].kneighbors(X_sample_processed);


recommendatation = []
for index in indicies:
    print("The places are :", y.iloc[index], sep=("\n"))
    recommendatation.append(y.iloc[index])

joblib.dump(model, "model.pkl")
joblib.dump(y.reset_index(drop = True), "Places.pkl")
if __name__ == "__main__":
    print(distance, indicies, sep=("\n"))



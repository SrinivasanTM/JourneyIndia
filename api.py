import pandas as pd 
from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import joblib  
from open import generate_response
from fastapi.staticfiles import StaticFiles

try:
    model = joblib.load("model.pkl")
    places = joblib.load("Places.pkl")
    print("Model and places are loaded successfully")
except Exception as e :
    print("Model not loaded properly here :", e)

print("Libaray are imported successfully");

app = FastAPI()
app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)
templates = Jinja2Templates(directory = "template")

class Validation(BaseModel):
    Zone : str 
    State : str 
    City : str 
    Type : str 

@app.get("/", response_class = HTMLResponse)
def home(request : Request):
    try:
        return templates.TemplateResponse(
            request = request,
            name = "index.html"
        )
    except Exception as e:
        print("Something went wrong go through the error here")


@app.post("/recommendation")
def recom(request : Request, data : Validation = Form()):
    print(data)
    print(type(data))
    try:
        processd = pd.DataFrame({
            "Zone" : data.Zone,
            "State" : data.State,
            "City" : data.City,
            "Type" : data.Type
        }, index = [0])
        print(processd)
    except Exception as e:
        print("Dataframe is not proper here:", e)
    try:
        X_sample_processed = model.named_steps["preprocessing"].transform(processd)
        distance, indicies = model.named_steps["model"].kneighbors(X_sample_processed)
        print(distance, indicies)

        suggestetd_place = []

        for index in indicies:
            print(places.iloc[index])
            suggestetd_place.append(places.iloc[index].tolist())
            
    except Exception as e:
        print("Data are not fitted correctly in the model", e)
    llm_response = generate_response(suggestetd_place)   
    try:
        return templates.TemplateResponse(
            request = request,
            name = "index.html",
            context = {
                "recommendation": suggestetd_place,
                "llm_response" : llm_response
            }
            
        )
    except Exception as e :
        print("errro in the form", e)
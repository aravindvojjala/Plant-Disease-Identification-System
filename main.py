from fastapi import FastAPI, File, UploadFile,Form
import uvicorn
import numpy as np
from io import BytesIO
from PIL import Image
import tensorflow as tf

app=FastAPI()

POTATO_MODEL = tf.keras.models.load_model("models/potato_1.keras")
TOMATO_MODEL = tf.keras.models.load_model("models/tomato_1.keras")

POTATO_CLASSES = ["Potato___Early_blight","Potato___Late_blight","Potato___healthy"]
TOMATO_CLASSES = ["Tomato___Bacterial_spot", "Tomato___Early_blight", "Tomato___Late_blight",
                  "Tomato___Leaf_Mold", "Tomato___Septoria_leaf_spot","Tomato___Target_Spot",
                  "Tomato___healthy"]


@app.get("/ping")
async def ping():
    return "Hello, I am alive"

def read_file_as_image(data) -> np.ndarray:
    image = np.array(Image.open(BytesIO(data)))
    return image


@app.post("/predict")
async def predict(file: UploadFile = File(...), model: str = Form(...)):

    # Step 1: User selects tomato or potato (manual)
    model = model.lower()
    if model not in ["potato", "tomato"]:
        return {"error": "Please select either 'potato' or 'tomato'"}

    # Step 2: Read image normally
    image = read_file_as_image(await file.read())
    img_batch = np.expand_dims(image, 0)

    # Step 3: Run correct model
    if model == "potato":
        predictions = POTATO_MODEL.predict(img_batch)
        classes = POTATO_CLASSES
    elif model == "tomato":
        predictions = TOMATO_MODEL.predict(img_batch)
        classes = TOMATO_CLASSES
    else:
        return {"error": "Invalid model name"}

    predicted_class = classes[np.argmax(predictions[0])]
    confidence = np.max(predictions[0])
    return {
        'selected_model': model,
        'class': predicted_class,
        'confidence':float(confidence)
    }


if __name__ == "__main__":
    uvicorn.run(app, host='localhost', port=8000)
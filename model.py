# model.py

import torch
from PIL import Image
from transformers import AutoImageProcessor, AutoModelForImageClassification


class DeepfakeDetector:

    def __init__(self):

        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        self.processor = AutoImageProcessor.from_pretrained(
            "dima806/deepfake_vs_real_image_detection"
        )

        self.model = AutoModelForImageClassification.from_pretrained(
            "dima806/deepfake_vs_real_image_detection"
        ).to(self.device)

        self.model.eval()


    def predict(self, image_path):

        image = Image.open(image_path).convert("RGB")

        inputs = self.processor(
            images=image,
            return_tensors="pt"
        ).to(self.device)

        with torch.no_grad():

            outputs = self.model(**inputs)

            probabilities = torch.nn.functional.softmax(
                outputs.logits,
                dim=1
            )

            confidence, prediction = torch.max(probabilities, dim=1)

        label = self.model.config.id2label[prediction.item()]

        return {
            "label": label,
            "confidence": round(confidence.item() * 100, 2)
        }


detector = DeepfakeDetector()

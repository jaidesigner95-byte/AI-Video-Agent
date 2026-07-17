import cv2
import numpy as np
import insightface


class FaceEngine:

    def __init__(self):

        self.app = insightface.app.FaceAnalysis(
            name="buffalo_l"
        )

        self.app.prepare(
            ctx_id=0 if cv2.cuda.getCudaEnabledDeviceCount() > 0 else -1,
            det_size=(640, 640)
        )

    # ------------------------------------------

    def load_image(self, image_path):

        image = cv2.imread(image_path)

        if image is None:
            raise Exception(f"Cannot load image : {image_path}")

        return image

    # ------------------------------------------

    def detect_faces(self, image):

        return self.app.get(image)

    # ------------------------------------------

    def get_embedding(self, image_path):

        image = self.load_image(image_path)

        faces = self.detect_faces(image)

        if len(faces) == 0:
            raise Exception("No face detected.")

        face = max(
            faces,
            key=lambda x: (
                x.bbox[2] - x.bbox[0]
            ) * (
                x.bbox[3] - x.bbox[1]
            )
        )

        embedding = np.array(face.embedding).astype(np.float32)

        return embedding
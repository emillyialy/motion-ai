from insightface.app import FaceAnalysis

def init_face_model():
    app = FaceAnalysis()
    app.prepare(ctx_id=0)
    return app
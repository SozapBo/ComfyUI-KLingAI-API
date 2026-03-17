from .prediction import Prediction, VideoPredictionResponse


class MotionControl(Prediction):
    model_name: str = None
    image: str = None
    video_url: str = None
    prompt: str = None
    mode: str = None
    character_orientation: str = None
    keep_original_sound: bool = True
    element_list: list = None

    def __init__(self):
        super().__init__()
        self._request_method = "POST"
        self._request_path = "/v1/videos/motion-control"
        self._query_prediction_info_method = "GET"
        self._query_prediction_info_path = "/v1/videos/motion-control"
        self._response_cls = VideoPredictionResponse

    def to_dict(self):
        result = {}
        for key in ['model_name', 'image', 'video_url', 'prompt', 'mode',
                     'character_orientation', 'keep_original_sound']:
            value = getattr(self, key, None)
            if value is not None:
                result[key] = value

        if self.element_list:
            result['element_list'] = self.element_list

        return result

from extract import APIExtractor
from transform import UserTransformer
from load import CSVLoader
from logger import setup_logging
from router import get_users_url
setup_logging()
api_extractor = APIExtractor(get_users_url())
api_extractor.extract()
transform = UserTransformer(api_extractor.extract())
validate = transform.validate()
transformed_data = transform.transform()
loader = CSVLoader(transformed_data, "programs/fetch_api/datas/cleaned/users_ready.csv")
loader.load()
from pipeline import Pipeline
pipeline = Pipeline(
    api_extractor=api_extractor,
    transformer=transform,
    loader=loader)

pipeline.run_pipeline()
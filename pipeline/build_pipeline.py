from pathlib import Path 

project_folder = Path(__file__).resolve().parent.parent

import sys  
sys.path.insert(0, str(project_folder))

print(sys.path[:3])
print(project_folder)

from src.data_loader import AnimeDataLoader
from src.vector_store import VectorStoreBuilder
from utils.logger import get_logger
from utils.custom_exception import CustomException
from dotenv import load_dotenv, find_dotenv

_ = load_dotenv(find_dotenv(),override=True)


logger = get_logger(__name__)

def main():
    try:
        logger.info("Stating the Build pipelin")
        anime_loader = AnimeDataLoader("data/anime_with_synopsis.csv", "data/anime_update.csv")
        processed_csv = anime_loader.load_and_process()
        
        logger.info("Anime csv data file have been processed")
        vector_store_builder = VectorStoreBuilder(processed_csv)
        vector_store_builder.build_and_save_vectorstore()
        logger.info("Vector Database has been build successfully")

        logger.info("Pipeline Built has been successful")


    
    except Exception as e:
        logger.error(f"Failed to initialized build pipeline {str(e)}")
        raise CustomException("error during pipeline build," ,e )

main()
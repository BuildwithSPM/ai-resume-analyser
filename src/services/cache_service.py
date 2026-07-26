import hashlib
import json
import os
from pathlib import Path
from config.cache import (
    CACHE_ENABLED,
    CACHE_DIRECTORY, 
    CACHE_FILE_EXTENSION, 
    CACHE_VERSION,
)

class CacheService:
    def __init__(self):
        self.cache_enabled = CACHE_ENABLED
        self.cache_directory = Path(CACHE_DIRECTORY)
        self.cache_file_extension = CACHE_FILE_EXTENSION
        self.cache_version = CACHE_VERSION

        if self.cache_enabled:
            self.cache_directory.mkdir(parents=True, exist_ok=True)

    def generate_cache_key(self, prompt) -> str:
        # Generate a unique cache
        #  key based on the prompt and cache version
        cache_input = self.cache_version + prompt
        cache_input = cache_input.encode('utf-8')
        hash_object = hashlib.sha256(cache_input)
        return f"{hash_object.hexdigest()}"

    def get_cache_file(self, key: str) -> Path:
        return self.cache_directory / f"{key}{self.cache_file_extension}"

    def generate_cache_file(self, key: str) -> Path:
        cache_file = self.get_cache_file(key)
        cache_file.parent.mkdir(parents=True, exist_ok=True)
        return cache_file

    def load(
            self,prompt:str,
            ):
        if not self.cache_enabled:
            return None
        key = self.generate_cache_key(prompt)
        cache_file = self.get_cache_file(key)
        if not cache_file.exists():
            return None

        try:
            with cache_file.open("r",encoding="utf-8") as file:
                return json.load(file)
        except json.JSONDecodeError:
            cache_file.unlink(missing_ok=True)  # Remove corrupted cache file
            return None

    def save(self, prompt:str, response:dict)->None:
        if not self.cache_enabled:
            return
        key = self.generate_cache_key(prompt)
        cache_file = self.generate_cache_file(key)
        with cache_file.open("w",encoding="utf-8") as file:
            json.dump(response,file,ensure_ascii=False,indent=4)
        
#print(hashlib.sha256(b"hello").hexdigest())
'''data = {
    "name": 'siva'
}
print(json.dumps(data))'''
folder = Path("cache")
print(folder)
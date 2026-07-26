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
        cache_input =cache_input.encode('utf-8')
        hash_object = hashlib.sha256(cache_input)
        return f"{hash_object.hexdigest()}"
#print(hashlib.sha256(b"hello").hexdigest())
'''data = {
    "name": 'siva'
}
print(json.dumps(data))'''
folder = Path("cache")
print(folder)
"""
Word list manager - handles downloading and filtering word lists
"""

import urllib.request
from pathlib import Path
from typing import List, Set, Dict, Any


class WordListManager:
    """Manages word list downloading, loading, and filtering"""
    
    def __init__(self, config: Dict[str, Any]):
        """
        Initialize word list manager.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.word_list_config = config['word_list']
        self.word_list: Set[str] = set()
        
        # Ensure wordlists directory exists
        self.wordlists_dir = Path("wordlists")
        self.wordlists_dir.mkdir(exist_ok=True)
        
    def _download_file(self, url: str, save_path: Path, description: str) -> None:
        """
        Download a file from URL.
        
        Args:
            url: URL to download from
            save_path: Path where to save the file
            description: Description for logging
        """
        try:
            print(f"Downloading {description}...")
            urllib.request.urlretrieve(url, save_path)
            print(f"✓ Downloaded to {save_path}")
        except Exception as e:
            print(f"✗ Failed to download {description}: {e}")
            raise
    
    def _load_dictionary_file(self, filename: str, url: str, name: str) -> Set[str]:
        """
        Load a single dictionary file, downloading if necessary.
        
        Args:
            filename: Name of the file
            url: URL to download from
            name: Display name for logging
            
        Returns:
            Set of words from the dictionary
        """
        file_path = self.wordlists_dir / filename
        
        # Download if missing
        if not file_path.exists():
            try:
                self._download_file(url, file_path, name)
            except Exception as e:
                print(f"✗ Skipping {name}")
                return set()
        
        # Load words
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                words = set(word.strip().lower() for word in f if word.strip())
                print(f"  Loaded {len(words):,} words from {name}")
                return words
        except Exception as e:
            print(f"✗ Failed to load {name}: {e}")
            return set()
    
    def _load_word_list(self) -> Set[str]:
        """
        Load word lists from all configured sources.
        
        Returns:
            Combined set of words in lowercase
        """
        all_words = set()
        sources = self.word_list_config.get('sources', ['twl06'])
        
        # Convert single source string to list for backwards compatibility
        if isinstance(sources, str):
            sources = [sources]
        
        # Dictionary source definitions
        source_configs = {
            'twl06': {
                'filename': 'twl06.txt',
                'url': 'http://www.wordgamedictionary.com/twl06/download/twl06.txt',
                'name': 'TWL06 (US Scrabble)'
            },
            'sowpods': {
                'filename': 'sowpods.txt',
                'url': 'http://www.wordgamedictionary.com/sowpods/download/sowpods.txt',
                'name': 'SOWPODS (International Scrabble)'
            },
            'enable1': {
                'filename': 'enable1.txt',
                'url': 'https://raw.githubusercontent.com/dolph/dictionary/master/enable1.txt',
                'name': 'Enable1 (Word Games)'
            },
            'words_alpha': {
                'filename': 'words_alpha.txt',
                'url': 'https://raw.githubusercontent.com/dwyl/english-words/master/words_alpha.txt',
                'name': 'Words Alpha (Comprehensive)'
            },
            'community': {
                'filename': 'words_alpha.txt',
                'url': 'https://raw.githubusercontent.com/dwyl/english-words/master/words_alpha.txt',
                'name': 'Community (Words Alpha - Spelling Bee Optimized)'
            }
        }
        
        print(f"Loading word lists from sources: {', '.join(sources)}")
        
        # Load each configured source
        for source in sources:
            if source in source_configs:
                config = source_configs[source]
                words = self._load_dictionary_file(
                    config['filename'],
                    config['url'],
                    config['name']
                )
                all_words.update(words)
            else:
                print(f"⚠ Unknown source: {source}")
        
        # Add custom additions if they exist
        custom_file = self.wordlists_dir / "custom_additions.txt"
        if custom_file.exists():
            print("Loading custom word additions...")
            try:
                with open(custom_file, 'r', encoding='utf-8', errors='ignore') as f:
                    custom_words = set(word.strip().lower() for word in f if word.strip())
                    all_words.update(custom_words)
                    print(f"  Added {len(custom_words)} custom words")
            except Exception as e:
                print(f"✗ Failed to load custom additions: {e}")
        
        return all_words
    
    def get_valid_words(self, available_letters: List[str], center_letter: str) -> List[str]:
        """
        Filter words that can be formed with given letters.
        
        Args:
            available_letters: List of available letters
            center_letter: The required center letter
            
        Returns:
            Sorted list of valid words
        """
        # Load word list if not already loaded
        if not self.word_list:
            self.word_list = self._load_word_list()
            print(f"Total unique words in combined dictionary: {len(self.word_list):,}")
        
        min_length = self.word_list_config['min_length']
        max_length = self.word_list_config['max_length']
        
        valid_words = []
        
        for word in self.word_list:
            # Check word length constraints
            if len(word) < min_length or len(word) > max_length:
                continue
            
            # Must contain center letter
            if center_letter not in word:
                continue
            
            # Check if word uses only available letters
            valid = True
            for char in set(word):
                if char not in available_letters:
                    valid = False
                    break
            
            if valid:
                valid_words.append(word)
        
        return sorted(set(valid_words))

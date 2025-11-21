"""
Typing simulator - simulates human-like keyboard typing
"""

import time
import random
from playwright.sync_api import Page
from typing import Dict, Any


class TypingSimulator:
    """Simulates human-like typing with random delays"""
    
    def __init__(self, page: Page, config: Dict[str, Any]):
        """
        Initialize typing simulator.
        
        Args:
            page: Playwright Page object
            config: Configuration dictionary
        """
        self.page = page
        self.config = config
        self.min_delay = config['timing']['typing_speed']['min_delay']
        self.max_delay = config['timing']['typing_speed']['max_delay']
    
    def type_word(self, word: str) -> None:
        """
        Type word letter by letter with random delays.
        
        Args:
            word: Word to type
        """
        for char in word:
            self.page.keyboard.press(char)
            delay = random.uniform(self.min_delay, self.max_delay)
            time.sleep(delay)

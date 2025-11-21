"""
Browser controller - handles Playwright browser automation
"""

from playwright.sync_api import sync_playwright, Page, Browser
from typing import Dict, Any, List, Optional


class BrowserController:
    """Manages browser automation with Playwright"""
    
    def __init__(self, config: Dict[str, Any]):
        """
        Initialize browser controller.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.playwright = None
        self.browser: Optional[Browser] = None
        self.page: Optional[Page] = None
        
    def start(self) -> Page:
        """
        Start browser and navigate to game.
        
        Returns:
            Playwright Page object
        """
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=not self.config['output']['show_browser']
        )
        self.page = self.browser.new_page()
        self.page.goto(self.config['server']['url'])
        
        # Wait for game to load
        self.page.wait_for_selector(
            self.config['selectors']['hive'],
            timeout=self.config['server']['load_timeout']
        )
        
        return self.page
    
    def get_center_letter(self) -> str:
        """
        Extract center letter from the game.
        
        Returns:
            Center letter in lowercase
        """
        center_element = self.page.locator(
            self.config['selectors']['center_letter']
        ).first
        return center_element.inner_text().strip().lower()
    
    def get_all_letters(self) -> List[str]:
        """
        Extract all available letters from the game.
        
        Returns:
            List of letters in lowercase
        """
        all_cells = self.page.locator(
            self.config['selectors']['all_cells']
        ).all()
        
        return [
            cell.inner_text().strip().lower()
            for cell in all_cells
            if cell.inner_text().strip()
        ]
    
    def stop(self) -> None:
        """Close browser and cleanup"""
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()

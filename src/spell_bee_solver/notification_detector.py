"""
Notification detector - checks for game response messages
"""

import time
from playwright.sync_api import Page
from typing import Dict, Any, Optional, Tuple


class NotificationDetector:
    """Detects and reads game notification messages"""
    
    def __init__(self, page: Page, config: Dict[str, Any]):
        """
        Initialize notification detector.
        
        Args:
            page: Playwright Page object
            config: Configuration dictionary
        """
        self.page = page
        self.config = config
        self.notification_ids = [
            "#too-short", "#good", "#great", "#amazing",
            "#pangram", "#already-found", "#invalid-word", "#miss-center"
        ]
    
    def wait_for_notification(self, max_wait: float = 0.8) -> Optional[Tuple[str, str, float]]:
        """
        Wait for notification to appear and stabilize.
        
        Continuously monitors notifications and tracks the one with highest opacity.
        Returns when opacity > 0.8 or after timeout.
        
        Args:
            max_wait: Maximum time to wait in seconds
            
        Returns:
            Tuple of (response_text, notification_id, opacity) or None if not found
        """
        start_time = time.time()
        best_notification = None
        best_opacity = 0
        
        while time.time() - start_time < max_wait:
            for notif_id in self.notification_ids:
                try:
                    element = self.page.locator(notif_id)
                    display = element.evaluate("el => window.getComputedStyle(el).display")
                    opacity = float(element.evaluate("el => window.getComputedStyle(el).opacity"))
                    
                    if display != "none" and opacity > best_opacity:
                        best_opacity = opacity
                        best_notification = (element.inner_text(), notif_id, opacity)
                        
                        # If opacity is very high, we found it
                        if opacity > 0.8:
                            return best_notification
                except:
                    continue
            
            time.sleep(0.05)  # Check every 50ms
        
        return best_notification if best_opacity > 0.3 else None

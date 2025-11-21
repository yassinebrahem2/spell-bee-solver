"""
Spelling Bee Solver - Main Entry Point
Automates solving Spelling Bee word puzzle games using browser automation.
"""

from src.spell_bee_solver.config_loader import load_config
from src.spell_bee_solver.word_list_manager import WordListManager
from src.spell_bee_solver.browser_controller import BrowserController
from src.spell_bee_solver.notification_detector import NotificationDetector
from src.spell_bee_solver.typing_simulator import TypingSimulator
from datetime import datetime
from pathlib import Path


def main():
    """Main execution function"""
    # Load configuration
    config = load_config()
    
    # Initialize components
    word_manager = WordListManager(config)
    browser = BrowserController(config)
    
    try:
        # Start browser and navigate to game
        page = browser.start()
        
        # Extract game letters
        center_letter = browser.get_center_letter()
        all_letters = browser.get_all_letters()
        
        print(f"Center letter: {center_letter}")
        print(f"All letters: {all_letters}")
        
        # Load and filter word list
        print(f"Loading word list...")
        valid_words = word_manager.get_valid_words(all_letters, center_letter)
        print(f"Valid words to try: {len(valid_words)}")
        print("=" * 50)
        
        # Initialize game components
        typing_sim = TypingSimulator(page, config)
        notif_detector = NotificationDetector(page, config)
        
        found_words = []
        rejected_words = []
        no_notification = []
        
        progress_interval = config['output']['print_progress_every']
        pause_time = config['timing']['pause_between_attempts']
        
        # Test each word
        for i, word in enumerate(valid_words):
            # Type word with human-like delays
            typing_sim.type_word(word)
            
            # Submit
            page.keyboard.press("Enter")
            
            # Check notification
            result = notif_detector.wait_for_notification()
            
            if result:
                response_text, notif_id, opacity = result
                
                if any(keyword in response_text.lower() 
                       for keyword in ["good", "great", "amazing", "pangram"]):
                    found_words.append(word)
                    print(f"✓ [{i+1}/{len(valid_words)}] {word} - {response_text}")
                
                elif "already found" in response_text.lower():
                    print(f"↻ [{i+1}/{len(valid_words)}] {word} - {response_text}")
                
                else:
                    rejected_words.append(word)
                    if config['output']['print_rejected']:
                        print(f"✗ [{i+1}/{len(valid_words)}] {word} - {response_text}")
            else:
                no_notification.append(word)
                if config['output']['print_rejected']:
                    print(f"? [{i+1}/{len(valid_words)}] {word} - No notification detected")
            
            if (i + 1) % progress_interval == 0:
                print(f"  [{i+1}/{len(valid_words)}] Progress - Found: {len(found_words)}, Rejected: {len(rejected_words)}")
            
            # Pause between attempts
            import time
            time.sleep(pause_time)
        
        # Print results
        print("\n" + "=" * 50)
        print(f"RESULTS:")
        print(f"Found {len(found_words)} valid words:")
        for word in found_words:
            print(f"  - {word}")
        
        print(f"\nTotal tested: {len(valid_words)}")
        print(f"Accepted: {len(found_words)}")
        print(f"Rejected: {len(rejected_words)}")
        print(f"No notification: {len(no_notification)}")
        
        # Take screenshot
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        screenshot_path = Path("screenshots") / f"results_{timestamp}.png"
        screenshot_path.parent.mkdir(exist_ok=True)
        page.screenshot(path=str(screenshot_path), full_page=True)
        print(f"\nScreenshot saved: {screenshot_path}")
        
        # Wait for user input before closing
        input("\nPress Enter to close the browser...")
        
    finally:
        browser.stop()


if __name__ == "__main__":
    main()

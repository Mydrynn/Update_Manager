"""
Basic tests for the Update Manager
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from update_manager import UpdateManager


def test_update_manager_initialization():
    """Test that UpdateManager initializes correctly"""
    manager = UpdateManager()
    assert manager is not None
    assert manager.get_updates() == []


def test_add_update():
    """Test adding an update"""
    manager = UpdateManager()
    update = {"version": "1.0.0", "description": "Initial release"}
    manager.add_update(update)
    assert len(manager.get_updates()) == 1
    assert manager.get_updates()[0] == update


def test_check_for_updates():
    """Test checking for updates"""
    manager = UpdateManager()
    # No updates
    assert manager.check_for_updates() is False
    
    # Add an update
    manager.add_update({"version": "1.0.0"})
    assert manager.check_for_updates() is True


if __name__ == "__main__":
    test_update_manager_initialization()
    test_add_update()
    test_check_for_updates()
    print("All tests passed!")

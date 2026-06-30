import os
import tempfile
import unittest
import contact_manager


class ContactManagerTests(unittest.TestCase):
    def setUp(self):
        contact_manager.contacts = {}

    def test_add_contact_valid(self):
        success, message = contact_manager.add_contact(
            "Rahul", "9876543210", "rahul@gmail.com", "Bangalore", "Friends"
        )
        self.assertTrue(success)
        self.assertEqual(message, "Contact added successfully.")
        self.assertIn("Rahul", contact_manager.contacts)

    def test_add_contact_invalid_phone(self):
        success, message = contact_manager.add_contact(
            "Rohit", "abc", "rohit@gmail.com", "Delhi", "Work"
        )
        self.assertFalse(success)
        self.assertEqual(message, "Invalid phone number format.")

    def test_search_contact(self):
        contact_manager.add_contact("Rahul", "9876543210")
        result = contact_manager.search_contact("Rahul")
        self.assertIn("Rahul", result)

    def test_update_contact(self):
        contact_manager.add_contact("Rahul", "9876543210", "rahul@gmail.com")
        success, message = contact_manager.update_contact(
            "Rahul", phone="9123456789", email="new@gmail.com"
        )
        self.assertTrue(success)
        self.assertEqual(message, "Contact updated successfully.")
        self.assertEqual(contact_manager.contacts["Rahul"]["phone"], "9123456789")

    def test_delete_contact(self):
        contact_manager.add_contact("Rahul", "9876543210")
        success, message = contact_manager.delete_contact("Rahul")
        self.assertTrue(success)
        self.assertEqual(message, "Contact deleted successfully.")
        self.assertNotIn("Rahul", contact_manager.contacts)

    def test_display_contact_format(self):
        contact_manager.add_contact("Rahul", "9876543210", "rahul@gmail.com", "Bangalore", "Friends")
        expected_line = "Name      : Rahul"
        output = contact_manager.display_contact("Rahul", contact_manager.contacts["Rahul"])
        self.assertIn(expected_line, output)

    def test_save_load_file(self):
        contact_manager.add_contact("Rahul", "9876543210", "rahul@gmail.com", "Bangalore", "Friends")
        with tempfile.NamedTemporaryFile(delete=False, suffix=".json") as tmp:
            filename = tmp.name
        try:
            contact_manager.save_to_file(filename)
            contact_manager.contacts = {}
            contact_manager.load_from_file(filename)
            self.assertIn("Rahul", contact_manager.contacts)
        finally:
            os.remove(filename)


if __name__ == "__main__":
    unittest.main()
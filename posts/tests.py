from django.contrib.auth import get_user_model
from django.test import TestCase
from .models import Post


class BlogTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        # Create a test user
        cls.user = get_user_model().objects.create_user(
            username="testuser",
            email="test@email.com",
            password="secret",
        )

        # Create a test post
        cls.post = Post.objects.create(
            author=cls.user,
            title="A good title",
            body="Nice body content",
        )

    def test_post_model(self):
        # Check if the post's author username is correct
        self.assertEqual(self.post.author.username, "testuser")

        # Check if the title is correct
        self.assertEqual(self.post.title, "A good title")

        # Check if the body is correct
        self.assertEqual(self.post.body, "Nice body content")

        # Check if __str__ method returns title
        self.assertEqual(str(self.post), "A good title")

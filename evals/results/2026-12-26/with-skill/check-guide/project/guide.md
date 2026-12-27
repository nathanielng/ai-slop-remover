# Uploading large files

File uploads are a crucial part of any modern application. When it comes to large files, getting them right matters more than ever.

Files over 100 MB go to a queue, and a worker picks them up within a minute — two at busy times. A queue hides a slow worker. It does not speed one up. If uploads take longer than that, check the worker first.

The limit is per user, not per team. One user can have 5 uploads waiting.

Studies show that users abandon slow uploads. Uploads that fail are kept for 7 days, highlighting our dedication to reliability.

To retry a failed upload, open **Activity** and choose **Retry**.

By following these guidelines, you'll be well on your way to a smooth upload experience.

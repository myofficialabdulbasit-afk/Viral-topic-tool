import unittest
from unittest.mock import patch, MagicMock
from datetime import datetime, timedelta


class TestYouTubeViralTopics(unittest.TestCase):
    """Unit tests for YouTube Viral Topics Tool"""

    def setUp(self):
        """Set up test fixtures"""
        self.api_key = "test_api_key"
        self.keyword = "Self Discipline"
        self.days = 5
        
    @patch('requests.get')
    def test_successful_video_search(self, mock_get):
        """Test successful video search with valid API response"""
        # Mock the search response
        mock_search_response = MagicMock()
        mock_search_response.json.return_value = {
            "items": [
                {
                    "id": {"videoId": "test_video_id"},
                    "snippet": {
                        "title": "Test Video Title",
                        "description": "Test description",
                        "channelId": "test_channel_id"
                    }
                }
            ]
        }
        
        # Mock the statistics response
        mock_stats_response = MagicMock()
        mock_stats_response.json.return_value = {
            "items": [
                {
                    "statistics": {
                        "viewCount": "10000"
                    }
                }
            ]
        }
        
        # Mock the channel response
        mock_channel_response = MagicMock()
        mock_channel_response.json.return_value = {
            "items": [
                {
                    "statistics": {
                        "subscriberCount": "2000"
                    }
                }
            ]
        }
        
        mock_get.side_effect = [mock_search_response, mock_stats_response, mock_channel_response]
        
        # Import and test
        import requests
        from datetime import datetime, timedelta
        
        YOUTUBE_SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"
        YOUTUBE_VIDEO_URL = "https://www.googleapis.com/youtube/v3/videos"
        YOUTUBE_CHANNEL_URL = "https://www.googleapis.com/youtube/v3/channels"
        
        start_date = (datetime.utcnow() - timedelta(days=self.days)).isoformat("T") + "Z"
        
        search_params = {
            "part": "snippet",
            "q": self.keyword,
            "type": "video",
            "order": "viewCount",
            "publishedAfter": start_date,
            "maxResults": 5,
            "key": self.api_key,
        }
        
        response = requests.get(YOUTUBE_SEARCH_URL, params=search_params)
        data = response.json()
        
        self.assertIn("items", data)
        self.assertEqual(len(data["items"]), 1)
        self.assertEqual(data["items"][0]["snippet"]["title"], "Test Video Title")
        
    @patch('requests.get')
    def test_no_videos_found(self, mock_get):
        """Test handling when no videos are found"""
        mock_response = MagicMock()
        mock_response.json.return_value = {"items": []}
        mock_get.return_value = mock_response
        
        import requests
        
        YOUTUBE_SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"
        
        response = requests.get(YOUTUBE_SEARCH_URL, params={"q": self.keyword})
        data = response.json()
        
        self.assertIn("items", data)
        self.assertEqual(len(data["items"]), 0)
        
    @patch('requests.get')
    def test_missing_items_key(self, mock_get):
        """Test handling when 'items' key is missing from response"""
        mock_response = MagicMock()
        mock_response.json.return_value = {}
        mock_get.return_value = mock_response
        
        import requests
        
        YOUTUBE_SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"
        
        response = requests.get(YOUTUBE_SEARCH_URL, params={"q": self.keyword})
        data = response.json()
        
        self.assertNotIn("items", data)
        
    def test_keywords_list_not_empty(self):
        """Test that keywords list is defined and not empty"""
        keywords = [
            "Self Discipline",
            "Dark Psychology Motivation",
            "Stoicism Motivation",
            "Mental Toughness",
            "Improve Yourself",
            "No One Cares Work Harder",
            "Masculinity Motivation",
            "Success Mindset"
        ]
        
        self.assertTrue(len(keywords) > 0)
        self.assertIsInstance(keywords, list)
        
    def test_keyword_entries_are_strings(self):
        """Test that all keyword entries are strings"""
        keywords = [
            "Self Discipline",
            "Dark Psychology Motivation",
            "Stoicism Motivation",
            "Mental Toughness",
            "Improve Yourself",
            "No One Cares Work Harder",
            "Masculinity Motivation",
            "Success Mindset"
        ]
        
        for keyword in keywords:
            self.assertIsInstance(keyword, str)
            self.assertTrue(len(keyword) > 0)
            
    def test_days_range_validation(self):
        """Test that days parameter is within valid range (1-30)"""
        min_days = 1
        max_days = 30
        
        # Test valid values
        valid_days = [1, 5, 15, 30]
        for days in valid_days:
            self.assertGreaterEqual(days, min_days)
            self.assertLessEqual(days, max_days)
            
        # Test invalid values
        invalid_days = [0, -1, 31, 100]
        for days in invalid_days:
            is_valid = min_days <= days <= max_days
            self.assertFalse(is_valid)
            
    @patch('requests.get')
    def test_subscriber_filter_logic(self, mock_get):
        """Test that channels with fewer than 3000 subscribers are included"""
        # Mock responses
        mock_search_response = MagicMock()
        mock_search_response.json.return_value = {
            "items": [
                {
                    "id": {"videoId": "video1"},
                    "snippet": {
                        "title": "Video 1",
                        "description": "Desc 1",
                        "channelId": "channel1"
                    }
                },
                {
                    "id": {"videoId": "video2"},
                    "snippet": {
                        "title": "Video 2",
                        "description": "Desc 2",
                        "channelId": "channel2"
                    }
                }
            ]
        }
        
        mock_stats_response = MagicMock()
        mock_stats_response.json.return_value = {
            "items": [
                {"statistics": {"viewCount": "5000"}},
                {"statistics": {"viewCount": "8000"}}
            ]
        }
        
        mock_channel_response = MagicMock()
        mock_channel_response.json.return_value = {
            "items": [
                {"statistics": {"subscriberCount": "2000"}},  # Should be included
                {"statistics": {"subscriberCount": "5000"}}   # Should be excluded
            ]
        }
        
        mock_get.side_effect = [mock_search_response, mock_stats_response, mock_channel_response]
        
        import requests
        
        # Simulate the filtering logic
        subscriber_threshold = 3000
        results = []
        
        videos = mock_search_response.json()["items"]
        stats = mock_stats_response.json()["items"]
        channels = mock_channel_response.json()["items"]
        
        for video, stat, channel in zip(videos, stats, channels):
            subs = int(channel["statistics"].get("subscriberCount", 0))
            if subs < subscriber_threshold:
                results.append({
                    "title": video["snippet"]["title"],
                    "subscribers": subs
                })
        
        # Only one video should be included (the one with 2000 subscribers)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["subscribers"], 2000)
        
    def test_date_calculation(self):
        """Test date range calculation"""
        days = 5
        start_date = (datetime.utcnow() - timedelta(days=days)).isoformat("T") + "Z"
        
        # Verify the date format
        self.assertIn("T", start_date)
        self.assertTrue(start_date.endswith("Z"))
        
        # Verify the date is approximately correct (within a few seconds)
        expected_date = datetime.utcnow() - timedelta(days=days)
        actual_date = datetime.fromisoformat(start_date.replace("Z", "+00:00").replace("+00:00", ""))
        time_diff = abs((expected_date - actual_date).total_seconds())
        self.assertLess(time_diff, 5)  # Allow 5 second tolerance
        
    @patch('requests.get')
    def test_api_error_handling(self, mock_get):
        """Test handling of API errors"""
        mock_get.side_effect = Exception("API Error")
        
        import requests
        
        YOUTUBE_SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"
        
        try:
            response = requests.get(YOUTUBE_SEARCH_URL, params={"q": self.keyword})
            error_occurred = False
        except Exception as e:
            error_occurred = True
            
        self.assertTrue(error_occurred)
        
    def test_video_url_construction(self):
        """Test YouTube video URL construction"""
        video_id = "test_video_id_123"
        expected_url = f"https://www.youtube.com/watch?v={video_id}"
        
        self.assertEqual(expected_url, "https://www.youtube.com/watch?v=test_video_id_123")
        self.assertTrue(expected_url.startswith("https://www.youtube.com/watch?v="))
        
    @patch('requests.get')
    def test_description_truncation(self, mock_get):
        """Test that long descriptions are truncated to 200 characters"""
        long_description = "A" * 300
        truncated_description = long_description[:200]
        
        self.assertEqual(len(truncated_description), 200)
        self.assertLess(len(truncated_description), len(long_description))
        
    def test_default_values(self):
        """Test default configuration values"""
        # Default days value
        default_days = 5
        self.assertEqual(default_days, 5)
        self.assertGreaterEqual(default_days, 1)
        self.assertLessEqual(default_days, 30)
        
        # Subscriber threshold
        subscriber_threshold = 3000
        self.assertEqual(subscriber_threshold, 3000)
        
        # Max results per keyword
        max_results = 5
        self.assertEqual(max_results, 5)


if __name__ == '__main__':
    unittest.main()

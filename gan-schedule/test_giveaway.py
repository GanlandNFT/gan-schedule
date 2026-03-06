import unittest
from unittest.mock import patch

class TestGiveaway(unittest.TestCase):
    
    @patch('random.choice')
    def test_select_winner(self, mock_choice):
        # 测试赢家选择
        mock_choice.return_value = "user3"
        winner = select_winner(["user1", "user2", "user3", "user4", "user5"])
        self.assertEqual(winner, "user3")
    
    @patch('random.choice')
    def test_distribute_nft_prizes(self, mock_choice):
        # 测试 NFT 奖品分配
        mock_choice.return_value = {"id": 1, "name": "NFT_A", "value": 100}
        nft_prize = distribute_nft_prizes("user3")
        self.assertEqual(nft_prize["name"], "NFT_A")
        self.assertEqual(nft_prize["value"], 100)

    def test_draft_tweet(self):
        # 测试发推文内容
        tweet = draft_tweet()
        self.assertIn("$VISION giveaway", tweet)
        self.assertIn("Join now and win amazing NFT prizes", tweet)

if __name__ == '__main__':
    unittest.main()
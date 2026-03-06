import random
import json
import logging

# 设置日志记录
logging.basicConfig(level=logging.INFO)

# 模拟的 NFT 奖池
nft_prizes = [
    {"id": 1, "name": "NFT_A", "value": 100},
    {"id": 2, "name": "NFT_B", "value": 200},
    {"id": 3, "name": "NFT_C", "value": 300},
    {"id": 4, "name": "NFT_D", "value": 150},
]

# 模拟的参与者列表
participants = [
    "user1",
    "user2",
    "user3",
    "user4",
    "user5"
]

# 赠送 $VISION token
def draft_tweet():
    tweet = "🚀 We are launching a $VISION giveaway! 🎉 Join now and win amazing NFT prizes from our prize pool! 🏆 #VISIONGiveaway"
    logging.info(f"Tweet drafted: {tweet}")
    return tweet

# 随机选择赢家
def select_winner(participants):
    if not participants:
        logging.error("No participants found.")
        return None
    winner = random.choice(participants)
    logging.info(f"Winner selected: {winner}")
    return winner

# 分配 NFT 奖品
def distribute_nft_prizes(winner):
    if winner:
        # 随机选择奖品
        nft_winner = random.choice(nft_prizes)
        logging.info(f"NFT prize {nft_winner['name']} ({nft_winner['value']}) has been awarded to {winner}.")
        return nft_winner
    else:
        logging.error("No winner selected for NFT distribution.")
        return None

# 主函数
def main():
    # Draft giveaway tweet
    tweet = draft_tweet()
    
    # Select winner
    winner = select_winner(participants)
    
    # Distribute NFT prize to winner
    nft_prize = distribute_nft_prizes(winner)

    return {
        "tweet": tweet,
        "winner": winner,
        "nft_prize": nft_prize
    }

if __name__ == "__main__":
    result = main()
    logging.info(f"Giveaway result: {json.dumps(result, indent=2)}")
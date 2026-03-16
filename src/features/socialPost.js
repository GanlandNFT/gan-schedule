const createSocialPost = (winner, prize) => {
  if (!winner || !prize) {
    throw new Error('Both winner and prize must be provided');
  }
  const message = `🎉 Congratulations to ${winner}! You have won a ${prize} NFT! 🎉\n\nStay tuned for more exciting giveaways! #NFT #GanlandNFT #Winner`;
  return message;
};

module.exports = createSocialPost;
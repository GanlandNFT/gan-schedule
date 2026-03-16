const getRandomWinner = (participants) => {
  if (!Array.isArray(participants) || participants.length === 0) {
    throw new Error('Participants must be a non-empty array');
  }
  const randomIndex = Math.floor(Math.random() * participants.length);
  return participants[randomIndex];
};

module.exports = getRandomWinner;
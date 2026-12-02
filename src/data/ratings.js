const RATINGS_KEY = 'yalla_match_player_ratings'

export function getRatings() {
  return JSON.parse(localStorage.getItem(RATINGS_KEY) || '[]')
}

export function savePlayerRating(ratingData) {
  const ratings = getRatings()

  const alreadyRated = ratings.some(
    rating =>
      String(rating.matchId) === String(ratingData.matchId) &&
      String(rating.fromUserId) === String(ratingData.fromUserId) &&
      String(rating.toUserId) === String(ratingData.toUserId)
  )

  if (alreadyRated) {
    throw new Error('You have already rated this player in this match.')
  }

  if (String(ratingData.fromUserId) === String(ratingData.toUserId)) {
    throw new Error('You cannot rate yourself.')
  }

  const newRating = {
    ...ratingData,
    createdAt: new Date().toISOString()
  }

  ratings.push(newRating)

  localStorage.setItem(RATINGS_KEY, JSON.stringify(ratings))

  return newRating
}

export function getPlayerRatings(matchId, playerId) {
  return getRatings().filter(
    rating =>
      String(rating.matchId) === String(matchId) &&
      String(rating.toUserId) === String(playerId)
  )
}

export function getPlayerAverageRating(matchId, playerId) {
  const ratings = getPlayerRatings(matchId, playerId)

  if (!ratings.length) return 0

  const categories = [
    'passing',
    'shooting',
    'teamwork',
    'ballControl',
    'sportsmanship'
  ]

  let total = 0
  let count = 0

  ratings.forEach(rating => {
    categories.forEach(category => {
      const value = Number(rating[category])

      if (value >= 1 && value <= 5) {
        total += value
        count++
      }
    })
  })

  return count ? Number((total / count).toFixed(1)) : 0
}
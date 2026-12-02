
const API_URL = 'http://127.0.0.1:5000'

const USERS_KEY = 'yalla_match_users'
const CURRENT_USER_KEY = 'yalla_match_current_user'

// Get locally cached users (kept temporarily for compatibility)
export function getUsers() {
  return JSON.parse(localStorage.getItem(USERS_KEY) || '[]')
}

// Register a new user through Flask API
export async function registerUser(userData) {
  let response

  try {
    response = await fetch(`${API_URL}/register`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        name: userData.name.trim(),
        email: userData.email.trim().toLowerCase(),
        phone: userData.phone.trim(),
        password: userData.password
      })
    })
  } catch {
    throw new Error('Cannot connect to the server. Please try again.')
  }

  const data = await response.json()

  if (!response.ok || !data.success) {
    throw new Error(data.message || 'Registration failed.')
  }

  const safeUser = data.user

  localStorage.setItem(CURRENT_USER_KEY, JSON.stringify(safeUser))

  return safeUser
}

// Login through Flask API
export async function loginUser(email, password) {
  let response

  try {
    response = await fetch(`${API_URL}/login`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        email: email.trim().toLowerCase(),
        password
      })
    })
  } catch {
    throw new Error('Cannot connect to the server. Please try again.')
  }

  const data = await response.json()

  if (!response.ok || !data.success) {
    throw new Error(data.message || 'Invalid email or password.')
  }

  const safeUser = data.user

  localStorage.setItem(CURRENT_USER_KEY, JSON.stringify(safeUser))

  return safeUser
}

// Get currently logged-in user
export function getCurrentUser() {
  return JSON.parse(localStorage.getItem(CURRENT_USER_KEY) || 'null')
}

// Update the current user's profile through Flask API
export async function updateUserProfile(playerId, profileData) {
  let response

  try {
    response = await fetch(`${API_URL}/players/${playerId}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(profileData)
    })
  } catch {
    throw new Error('Cannot connect to the server. Please try again.')
  }

  const data = await response.json()

  if (!response.ok || !data.success) {
    throw new Error(data.message || 'Profile update failed.')
  }

  localStorage.setItem(CURRENT_USER_KEY, JSON.stringify(data.user))
  return data.user
}

// Logout
export function logoutUser() {
  localStorage.removeItem(CURRENT_USER_KEY)
}

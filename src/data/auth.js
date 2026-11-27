
const USERS_KEY = 'yalla_match_users'
const CURRENT_USER_KEY = 'yalla_match_current_user'

export function getUsers() {
  return JSON.parse(localStorage.getItem(USERS_KEY) || '[]')
}

export function registerUser(userData) {
  const users = getUsers()
  const email = userData.email.trim().toLowerCase()

  if (users.some(user => user.email === email)) {
    throw new Error('This email is already registered.')
  }

  const newUser = {
    id: Date.now(),
    name: userData.name.trim(),
    email,
    phone: userData.phone.trim(),
    password: userData.password,
    location: 'Damietta, Egypt',
    position: 'Midfielder',
    skill: 50
  }

  users.push(newUser)
  localStorage.setItem(USERS_KEY, JSON.stringify(users))

  const { password, ...safeUser } = newUser
  localStorage.setItem(CURRENT_USER_KEY, JSON.stringify(safeUser))

  return safeUser
}

export function loginUser(email, password) {
  const users = getUsers()

  const user = users.find(
    item =>
      item.email === email.trim().toLowerCase() &&
      item.password === password
  )

  if (!user) {
    throw new Error('Invalid email or password.')
  }

  const { password: userPassword, ...safeUser } = user

  localStorage.setItem(CURRENT_USER_KEY, JSON.stringify(safeUser))

  return safeUser
}

export function getCurrentUser() {
  return JSON.parse(localStorage.getItem(CURRENT_USER_KEY) || 'null')
}

export function logoutUser() {
  localStorage.removeItem(CURRENT_USER_KEY)
}

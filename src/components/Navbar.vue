<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { useRouter, RouterLink } from 'vue-router'
import { getCurrentUser, logoutUser } from '../data/auth'

const router = useRouter()

const currentUser = ref(getCurrentUser())

function updateUser() {
  currentUser.value = getCurrentUser()
}

function handleLogout() {
  logoutUser()
  currentUser.value = null
  router.push('/login')
}

onMounted(() => {
  window.addEventListener('auth-changed', updateUser)
})

onUnmounted(() => {
  window.removeEventListener('auth-changed', updateUser)
})
</script>

<template>
  <nav class="navbar">
    <div class="container navbar-content">

      <!-- Logo -->
      <RouterLink to="/" class="brand">
        <i class="bi bi-dribbble"></i>
        <span>Yalla <strong>Match</strong></span>
      </RouterLink>

      <!-- Navigation Links -->
      <div class="nav-links">
        <RouterLink to="/">Home</RouterLink>
        <RouterLink to="/pitches">Pitches</RouterLink>
        <RouterLink to="/matches">Matches</RouterLink>
        <RouterLink to="/friends">Friends</RouterLink>
        <RouterLink to="/about">About</RouterLink>
        <RouterLink to="/manager/dashboard">Manager</RouterLink>

      </div>
      <!-- Auth Buttons -->
      <div class="nav-actions">

        <template v-if="!currentUser">
          <RouterLink to="/login" class="login-link">
            Login
          </RouterLink>

          <RouterLink to="/register" class="register-btn">
            Join Now
            <i class="bi bi-arrow-up-right"></i>
          </RouterLink>
        </template>

        <template v-else>
          <RouterLink to="/profile" class="login-link">
            <i class="bi bi-person-circle"></i>
            {{ currentUser.name }}
          </RouterLink>

          <button class="logout-btn" @click="handleLogout">
            Logout
            <i class="bi bi-box-arrow-right"></i>
          </button>
        </template>

      </div>

    </div>
  </nav>
</template>

<style scoped>
.navbar {
  width: 100%;
  background: var(--bg-primary);
  padding: 20px 0;
  border-bottom: 1px solid var(--border-color);
}

.navbar-content {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

/* Logo */
.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  color: white;
  text-decoration: none;
  font-size: 24px;
  font-weight: 700;
}

.brand i,
.brand strong {
  color: var(--primary-color);
}

/* Links */
.nav-links {
  display: flex;
  align-items: center;
  gap: 32px;
}

.nav-links a {
  color: var(--text-secondary);
  text-decoration: none;
  font-size: 14px;
  transition: var(--transition-normal);
}

.nav-links a:hover,
.nav-links a.router-link-exact-active {
  color: var(--primary-color);
}

/* Buttons */
.nav-actions {
  display: flex;
  align-items: center;
  gap: 24px;
}

.login-link {
  color: white;
  text-decoration: none;
  font-size: 14px;
}

.login-link:hover {
  color: var(--primary-color);
}

.register-btn {
  display: flex;
  align-items: center;
  gap: 10px;
  background: var(--primary-color);
  color: #101810;
  padding: 12px 20px;
  border-radius: var(--radius-sm);
  text-decoration: none;
  font-weight: 700;
  transition: var(--transition-normal);
}

.register-btn:hover {
  background: var(--primary-hover);
  transform: translateY(-2px);
}

.logout-btn {
  display: flex;
  align-items: center;
  gap: 10px;
  background: transparent;
  color: #ff6b6b;
  border: 1px solid #ff6b6b;
  padding: 11px 18px;
  border-radius: var(--radius-sm);
  cursor: pointer;
  font-weight: 600;
}

.logout-btn:hover {
  background: #ff6b6b;
  color: white;
}
</style>

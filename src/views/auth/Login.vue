
<script setup>
import { ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'
import { loginUser } from '../../data/auth'

const router = useRouter()

const email = ref('')
const password = ref('')
const showPassword = ref(false)
const errorMessage = ref('')

function handleLogin() {
  errorMessage.value = ''

  if (!email.value.trim() || !password.value) {
    errorMessage.value = 'Please enter your email and password.'
    return
  }

 try {
  loginUser(email.value, password.value)

  // Update Navbar immediately
  window.dispatchEvent(new Event('auth-changed'))

  router.push('/profile')
} catch (error) {
  errorMessage.value = error.message
}
}
</script>

<template>
  <Navbar />

  <main class="auth-page">
    <div class="auth-container">
      <div class="auth-card">

        <div class="auth-heading">
          <div class="auth-logo">
            <i class="bi bi-trophy-fill"></i>
          </div>

          <span class="eyebrow">WELCOME BACK</span>
          <h1>Login to <span>Yalla Match</span></h1>
          <p>Sign in and get ready for your next match.</p>
        </div>

        <form @submit.prevent="handleLogin">

          <div class="form-group">
            <label>Email Address</label>
            <div class="input-wrapper">
              <i class="bi bi-envelope"></i>
              <input
                v-model="email"
                type="email"
                placeholder="example@email.com"
              >
            </div>
          </div>

          <div class="form-group">
            <label>Password</label>
            <div class="input-wrapper">
              <i class="bi bi-lock"></i>
              <input
                v-model="password"
                :type="showPassword ? 'text' : 'password'"
                placeholder="Enter your password"
              >
              <button
                type="button"
                class="password-toggle"
                @click="showPassword = !showPassword"
              >
                <i :class="showPassword ? 'bi bi-eye-slash' : 'bi bi-eye'"></i>
              </button>
            </div>
          </div>

          <p v-if="errorMessage" class="error-message">
            <i class="bi bi-exclamation-circle"></i>
            {{ errorMessage }}
          </p>

          <button class="submit-btn" type="submit">
            Login
            <i class="bi bi-arrow-right"></i>
          </button>

        </form>

        <div class="auth-switch">
          Don't have an account?
          <RouterLink to="/register">Create Account</RouterLink>
        </div>

        <div class="auth-footer">
          <i class="bi bi-shield-check"></i>
          Welcome back to the game.
        </div>

      </div>
    </div>
  </main>

  <Footer />
</template>

<style scoped>
.auth-page {
  min-height: 85vh;
  padding: 65px 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  background:
    radial-gradient(ellipse at top, rgba(57, 211, 83, .10), transparent 55%),
    #101810;
}

.auth-container {
  width: 100%;
  max-width: 480px;
}

.auth-card {
  padding: 42px;
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 20px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, .25);
}

.auth-heading {
  text-align: center;
  margin-bottom: 35px;
}

.auth-logo {
  width: 58px;
  height: 58px;
  display: grid;
  place-items: center;
  margin: 0 auto 18px;
  background: rgba(57, 211, 83, .12);
  color: #39D353;
  border-radius: 16px;
  font-size: 27px;
}

.eyebrow {
  color: #39D353;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 2px;
}

.auth-heading h1 {
  color: white;
  font-size: 28px;
  font-weight: 800;
  margin: 10px 0;
}

.auth-heading h1 span {
  color: #39D353;
}

.auth-heading p {
  color: #A7B3A8;
  font-size: 14px;
}

.form-group {
  margin-bottom: 22px;
}

.form-group label {
  display: block;
  color: #E8EEE9;
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 9px;
}

.input-wrapper {
  height: 52px;
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 0 15px;
  background: #101810;
  border: 1px solid #354438;
  border-radius: 9px;
  transition: .2s;
}

.input-wrapper:focus-within {
  border-color: #39D353;
  box-shadow: 0 0 0 3px rgba(57, 211, 83, .08);
}

.input-wrapper > i {
  color: #758278;
}

.input-wrapper input {
  width: 100%;
  height: 100%;
  background: transparent;
  border: 0;
  outline: 0;
  color: white;
  font-size: 14px;
}

.input-wrapper input::placeholder {
  color: #758278;
}

.password-toggle {
  color: #A7B3A8;
  background: transparent;
  border: 0;
}

.error-message {
  color: #ff7777;
  font-size: 13px;
  margin: 5px 0 15px;
}

.submit-btn {
  width: 100%;
  height: 52px;
  margin-top: 8px;
  border: 0;
  border-radius: 9px;
  background: #39D353;
  color: #101810;
  font-weight: 800;
  transition: .2s;
}

.submit-btn:hover {
  background: #2DBB46;
  transform: translateY(-2px);
}

.submit-btn i {
  margin-left: 8px;
}

.auth-switch {
  text-align: center;
  color: #A7B3A8;
  font-size: 14px;
  margin-top: 25px;
}

.auth-switch a {
  color: #39D353;
  font-weight: 700;
  text-decoration: none;
  margin-left: 5px;
}

.auth-footer {
  border-top: 1px solid #354438;
  margin-top: 25px;
  padding-top: 20px;
  text-align: center;
  color: #758278;
  font-size: 12px;
}

.auth-footer i {
  color: #39D353;
  margin-right: 5px;
}

@media (max-width: 576px) {
  .auth-card {
    padding: 28px 20px;
  }

  .auth-heading h1 {
    font-size: 24px;
  }
}
</style>

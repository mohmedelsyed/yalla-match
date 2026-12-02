
<script setup>
import { ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'
import { registerUser } from '../../data/auth'

const router = useRouter()

const name = ref('')
const email = ref('')
const phone = ref('')
const password = ref('')
const confirmPassword = ref('')
const showPassword = ref(false)
const errorMessage = ref('')
const loading = ref(false)

async function handleRegister() {
  errorMessage.value = ''

  if (
    !name.value.trim() ||
    !email.value.trim() ||
    !phone.value.trim() ||
    !password.value ||
    !confirmPassword.value
  ) {
    errorMessage.value = 'Please fill in all fields.'
    return
  }

  if (password.value.length < 6) {
    errorMessage.value = 'Password must be at least 6 characters.'
    return
  }

  if (password.value !== confirmPassword.value) {
    errorMessage.value = 'Passwords do not match.'
    return
  }

  try {
    loading.value = true

    await registerUser({
      name: name.value,
      email: email.value,
      phone: phone.value,
      password: password.value
    })

    window.dispatchEvent(new Event('auth-changed'))

    await router.push('/profile')
  } catch (error) {
    errorMessage.value = error.message
  } finally {
    loading.value = false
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

          <span class="eyebrow">JOIN THE GAME</span>
          <h1>Create Your <span>Account</span></h1>
          <p>Join Yalla Match and find your next football game.</p>
        </div>

        <form @submit.prevent="handleRegister">

          <div class="form-group">
            <label>Full Name</label>
            <div class="input-wrapper">
              <i class="bi bi-person"></i>
              <input v-model="name" type="text" placeholder="Enter your full name">
            </div>
          </div>

          <div class="form-group">
            <label>Email Address</label>
            <div class="input-wrapper">
              <i class="bi bi-envelope"></i>
              <input v-model="email" type="email" placeholder="example@email.com">
            </div>
          </div>

          <div class="form-group">
            <label>Phone Number</label>
            <div class="input-wrapper">
              <i class="bi bi-telephone"></i>
              <input v-model="phone" type="tel" placeholder="Enter your phone number">
            </div>
          </div>

          <div class="form-group">
            <label>Password</label>
            <div class="input-wrapper">
              <i class="bi bi-lock"></i>
              <input
                v-model="password"
                :type="showPassword ? 'text' : 'password'"
                placeholder="At least 6 characters"
              >
              <button type="button" class="password-toggle" @click="showPassword = !showPassword">
                <i :class="showPassword ? 'bi bi-eye-slash' : 'bi bi-eye'"></i>
              </button>
            </div>
          </div>

          <div class="form-group">
            <label>Confirm Password</label>
            <div class="input-wrapper">
              <i class="bi bi-shield-lock"></i>
              <input
                v-model="confirmPassword"
                type="password"
                placeholder="Confirm your password"
              >
            </div>
          </div>

          <p v-if="errorMessage" class="error-message">
            <i class="bi bi-exclamation-circle"></i>
            {{ errorMessage }}
          </p>

          <button class="submit-btn" type="submit" :disabled="loading">
            {{ loading ? 'Creating Account...' : 'Create Account' }}
            <i class="bi bi-arrow-right"></i>
          </button>

        </form>

        <div class="auth-switch">
          Already have an account?
          <RouterLink to="/login">Login</RouterLink>
        </div>

        <div class="auth-footer">
          <i class="bi bi-shield-check"></i>
          Your next football experience starts here.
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
  max-width: 510px;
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
  margin-bottom: 32px;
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
  font-size: 30px;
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
  margin-bottom: 18px;
}

.form-group label {
  display: block;
  color: #E8EEE9;
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 9px;
}

.input-wrapper {
  height: 50px;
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

.submit-btn:disabled {
  opacity: .7;
  cursor: not-allowed;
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
    font-size: 25px;
  }
}
</style>
